
from app.document_processor import extract_text_from_pdf
from app.chunking import chunk_text
from app.embeddings import generate_embeddings
from app.vector_store import store_chunks
from app.retrieval import search_policy

# Load the policy document
pages = extract_text_from_pdf("documents/test_policy.pdf")

# Divide the text into chunks
chunks = chunk_text(pages)

# Generate embeddings
embeddings = generate_embeddings(chunks)

# Store chunks in ChromaDB
store_chunks(chunks, embeddings)

# Ask a question
question = "How many annual leave days do employees get?"

# Retrieve relevant information
results = search_policy(question)

# Display the results
print("\nEmployee question:", question)

for result in results:
    print("\nRetrieved policy information:")
    print(result["text"])
    print("Page:", result["page"])
    print("Distance:", result["distance"])

