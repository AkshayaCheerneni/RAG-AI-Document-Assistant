from dotenv import load_dotenv
from google import genai

from retriever import retrieve

# Load environment variables
load_dotenv()

# Initialize Gemini client
client = genai.Client()


def ask_rag(question, model, index, chunks):

    # Retrieve relevant chunks from FAISS
    distances, indices = retrieve(
        question=question,
        model=model,
        index=index,
        chunks=chunks,
        k=5
    )

    # Check whether relevant information was retrieved
    if len(indices) == 0:
        return {
            "question": question,
            "answer": (
                "I could not find a sufficiently relevant answer "
                "in the provided document."
            ),
            "sources": []
        }

    # Prepare context and sources
    context_parts = []
    sources = []

    for i, index_number in enumerate(indices):

        chunk = chunks[int(index_number)]

        context_parts.append(chunk["text"])

        distance = float(distances[i])
        relevance_score = 1 / (1 + distance)

        sources.append({
            "pdf_page": chunk["page"],
            "chunk_index": int(index_number),
            "source": chunk["source"],
            "faiss_distance": round(distance, 4),
            "relevance_score": round(relevance_score, 3),
            "text": chunk["text"][:300]
        })

    # Combine retrieved chunks
    context = "\n\n".join(context_parts)

    # Create prompt
    prompt = f"""
You are a helpful document-based question-answering assistant.

Answer the question using only the provided document context.

Instructions:
1. Read all context sections before answering.
2. Combine relevant information from multiple sections.
3. Do not use outside knowledge.
4. Do not invent facts.
5. If the context contains enough information, provide a
   clear and complete answer.
6. If only part of the answer is available, explain that part
   and mention what is missing.
7. Only say the answer cannot be found when there is no
   relevant information in the context.
8. Keep the answer focused and avoid repetition.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    # Generate answer using Gemini
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    # Handle empty responses
    answer = response.text

    if not answer or not answer.strip():
        answer = (
            "Unable to generate an answer from the provided "
            "document context. Please try again."
        )

    # Return final result
    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }

