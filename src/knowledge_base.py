from pathlib import Path

from chunker import create_chunks
from embeddings import model, create_embeddings
from vector_store import create_vector_store


class KnowledgeBase:

    def __init__(self):
        self.chunks = []
        self.index = None
        self.pdf_name = None

    def load_document(self, pdf_path):

        pdf_path = Path(pdf_path)

        # Step 1: Extract text and create chunks
        new_chunks = create_chunks(pdf_path)

        # Step 2: Generate embeddings
        new_embeddings = create_embeddings(new_chunks)

        # Step 3: Create FAISS index
        new_index = create_vector_store(new_embeddings)

        # Update active document only after successful processing
        self.chunks = new_chunks
        self.index = new_index
        self.pdf_name = pdf_path.name

        return {
            "filename": self.pdf_name,
            "chunks": len(self.chunks),
            "vectors": self.index.ntotal
        }


# Create one active knowledge base
knowledge_base = KnowledgeBase()


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parent.parent
    pdf_path = project_root / "data" / "Knowledge_base.pdf"

    result = knowledge_base.load_document(pdf_path)

    print("Knowledge base created successfully!")
    print(result)