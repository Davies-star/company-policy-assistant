
import chromadb


# Create a persistent ChromaDB database
client = chromadb.PersistentClient(path="chroma_db")


# Create or access our policy collection
collection = client.get_or_create_collection(
    name="company_policies",
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(chunks, embeddings):
    ids = []
    documents = []
    metadatas = []

    for i, chunk in enumerate(chunks):
        ids.append(f"page_{chunk['page']}_chunk_{chunk['chunk']}")
        documents.append(chunk["text"])

        metadatas.append({
            "page": chunk["page"],
            "chunk": chunk["chunk"]
        })

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return collection
