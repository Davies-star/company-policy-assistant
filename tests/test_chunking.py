
from app.document_processor import extract_text_from_pdf
from app.chunking import chunk_text

pdf_path = "documents/test_policy.pdf"

pages = extract_text_from_pdf(pdf_path)

chunks = chunk_text(pages)

for chunk in chunks:
    print(f"\nPage: {chunk['page']}")
    print(f"Chunk: {chunk['chunk']}")
    print(chunk["text"])
