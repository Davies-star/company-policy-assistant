
import chromadb


# Create a persistent ChromaDB database
client = chromadb.PersistentClient(path="chroma_db")


# Create a collection for the Markdown policies
collection = client.get_or_create_collection(
    name="company_policy_sections",
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(chunks, embeddings):
    ids = []
    documents = []
    metadatas = []

    for chunk in chunks:

        # Create a unique ID for each policy section
        ids.append(
            f"{chunk['doc_id']}_section_{chunk['section']}"
        )

        # Store the actual policy text
        documents.append(chunk["text"])

        # Store citation information
        metadatas.append({
            "doc_id": chunk["doc_id"],
            "section": chunk["section"],
            "title": chunk["title"]
        })

    # Save everything in ChromaDB
    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return collection
