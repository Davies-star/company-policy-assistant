
from app.embeddings import model
from app.vector_store import collection


def search_policy(question, n_results=3):

    # Check whether the database contains information
    if collection.count() == 0:
        return []

    # Convert the employee's question into an embedding
    question_embedding = model.encode([question]).tolist()

    # Search ChromaDB for similar policy information
    results = collection.query(
        query_embeddings=question_embedding,
        n_results=min(n_results, collection.count())
    )

    # Prepare the search results
    retrieved_chunks = []

    for i in range(len(results["documents"][0])):
        retrieved_chunks.append({
            "text": results["documents"][0][i],
            "page": results["metadatas"][0][i]["page"],
            "chunk": results["metadatas"][0][i]["chunk"],
            "distance": results["distances"][0][i]
        })

    return retrieved_chunks
