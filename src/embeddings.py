from sentence_transformers import SentenceTransformer
import numpy as np

# Load the embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(chunks):

    if not chunks:
        raise ValueError("No chunks available to generate embeddings.")

    chunk_texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(chunk_texts)

    embeddings = np.array(embeddings).astype("float32")

    return embeddings


if __name__ == "__main__":

    from chunker import chunks

    embeddings = create_embeddings(chunks)

    print("Embeddings created successfully!")
    print("Number of chunks:", len(chunks))
    print("Number of embeddings:", len(embeddings))
    print("Embedding dimensions:", len(embeddings[0]))