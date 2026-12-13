
from app.embeddings import model
from app.vector_store import collection


def search_policy(question, n_results=3):

    # Check whether the database contains policy information
    if collection.count() == 0:
        return []

    # Convert the question into a numerical vector
    question_embedding = model.encode([question]).tolist()

    # Search for the most relevant policy sections
    results = collection.query(
        query_embeddings=question_embedding,
        n_results=min(n_results, collection.count())
    )

    # Store the retrieved policy sections
    retrieved_sections = []

    for i in range(len(results["documents"][0])):

        retrieved_sections.append({
            "doc_id": results["metadatas"][0][i]["doc_id"],
            "section": results["metadatas"][0][i]["section"],
            "title": results["metadatas"][0][i]["title"],
            "text": results["documents"][0][i],
            "distance": results["distances"][0][i]
        })

    return retrieved_sections
