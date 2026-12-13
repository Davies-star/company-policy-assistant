
from app.document_processor import extract_all_policy_sections
from app.chunking import chunk_text
from app.embeddings import generate_embeddings
from app.vector_store import store_chunks

# Extract policy sections
sections = extract_all_policy_sections("policies")

# Create chunks
chunks = chunk_text(sections)

# Generate embeddings
embeddings = generate_embeddings(chunks)

# Store chunks and embeddings in ChromaDB
collection = store_chunks(chunks, embeddings)

# Check stored data
print("Total chunks:", len(chunks))
print("Total embeddings:", len(embeddings))
print("Items stored in ChromaDB:", collection.count())

# Test retrieving a stored chunk
results = collection.query(
    query_embeddings=[embeddings[0]],
    n_results=1
)

print("\nRetrieval test:")
print("Retrieved document:", results["metadatas"][0][0]["doc_id"])
print("Retrieved section:", results["metadatas"][0][0]["section"])
print("Retrieved text:", results["documents"][0][0])
