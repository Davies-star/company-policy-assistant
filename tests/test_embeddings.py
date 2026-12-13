
from app.document_processor import extract_text_from_pdf
from app.chunking import chunk_text
from app.embeddings import generate_embeddings

pdf_path = "documents/test_policy.pdf"

pages = extract_text_from_pdf(pdf_path)
chunks = chunk_text(pages)
embeddings = generate_embeddings(chunks)

print("Number of chunks:", len(chunks))
print("Number of embeddings:", len(embeddings))
print("Vector dimensions:", len(embeddings[0]))
print("First embedding:", embeddings[0][:5])
