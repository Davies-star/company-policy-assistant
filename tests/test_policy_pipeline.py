
from app.document_processor import extract_all_policy_sections
from app.chunking import chunk_text
from app.embeddings import generate_embeddings
from app.vector_store import store_chunks
from app.retrieval import search_policy


# Step 1: Read policy documents
sections = extract_all_policy_sections("policies")
print("Sections found:", len(sections))


# Step 2: Convert sections into chunks
chunks = chunk_text(sections)
print("Chunks created:", len(chunks))


# Step 3: Generate embeddings
embeddings = generate_embeddings(chunks)
print("Embeddings generated:", len(embeddings))


# Step 4: Store chunks in ChromaDB
store_chunks(chunks, embeddings)
print("Chunks saved to ChromaDB")


# Step 5: Test policy searches
questions = [
    "How many annual leave days do employees get?",
    "What is the maximum domestic hotel cost?",
    "Can employees bring dogs to the office?"
]

for question in questions:
    print("\nQuestion:", question)

    results = search_policy(question)

    for result in results:
        print("Document:", result["doc_id"])
        print("Section:", result["section"])
        print("Distance:", round(result["distance"], 4))
        print("Text:", result["text"][:200])
