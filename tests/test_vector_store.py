
from app.document_processor import extract_text_from_pdf
from app.chunking import chunk_text
from app.embeddings import generate_embeddings
from app.vector_store import store_chunks

pdf_path = "documents/test_policy.pdf"

pages = extract_text_from_pdf(pdf_path)
chunks = chunk_text(pages)
embeddings = generate_embeddings(chunks)

collection = store_chunks(chunks, embeddings)

print("Chunks stored successfully!")
print("Total records:", collection.count())
