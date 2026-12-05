import numpy as np


def retrieve(question, model, index, chunks, k=3, max_distance=1.5):

    if index.ntotal == 0:
        raise ValueError("FAISS index is empty.")

    question_embedding = model.encode([question])
    question_embedding = np.array(question_embedding).astype("float32")

    distances, indices = index.search(question_embedding, k)

    valid_results = []

    for distance, index_number in zip(distances[0], indices[0]):

        if index_number == -1:
            continue

        if distance <= max_distance:
            valid_results.append((distance, index_number))

    if not valid_results:
        return np.array([]), np.array([], dtype=int)

    valid_distances = np.array([
        result[0] for result in valid_results
    ])

    valid_indices = np.array([
        result[1] for result in valid_results
    ], dtype=int)

    return valid_distances, valid_indices
