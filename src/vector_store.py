import faiss
import numpy as np


def create_vector_store(embeddings):

    if len(embeddings) == 0:
        raise ValueError("No embeddings available to create FAISS index.")

    embedding_matrix = np.array(embeddings).astype("float32")

    dimension = embedding_matrix.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embedding_matrix)

    return index


if __name__ == "__main__":

    from chunker import chunks
    from embeddings import create_embeddings

    embeddings = create_embeddings(chunks)

    index = create_vector_store(embeddings)

    print("FAISS vector database created successfully!")
    print("Number of vectors:", index.ntotal)
    print("Vector dimensions:", index.d)