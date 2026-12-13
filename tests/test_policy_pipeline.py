
from app.document_processor import extract_all_policy_sections
from app.chunking import chunk_text
from app.embeddings import generate_embeddings
from app.vector_store import store_chunks


# Step 1: Read policy documents
sections = extract_all_policy_sections("policies")
print("Sections found:", len(sections))


# Step 2: Create chunks
chunks = chunk_text(sections)
print("Chunks created:", len(chunks))


# Step 3: Generate embeddings
embeddings = generate_embeddings(chunks)
print("Embeddings generated:", len(embeddings))


# Step 4: Store chunks in ChromaDB
store_chunks(chunks, embeddings)
print("Chunks saved to ChromaDB")


print("\nPolicy pipeline completed successfully.")
