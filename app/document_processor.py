
from pypdf import PdfReader
from pathlib import Path


def extract_text_from_pdf(pdf_path):
    # Check whether the PDF file exists
    if not Path(pdf_path).is_file():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    # Open the PDF
    reader = PdfReader(pdf_path)

    # Store the text from each page
    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        extracted_pages.append({
            "page": page_number,
            "text": text
        })

    return extracted_pages
