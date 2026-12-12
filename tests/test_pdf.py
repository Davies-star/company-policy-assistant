
from app.document_processor import extract_text_from_pdf

pdf_path = "documents/test_policy.pdf"

pages = extract_text_from_pdf(pdf_path)

for page in pages:
    print(f"\nPage {page['page']}")
    print(page["text"])

