
from app.document_processor import extract_all_policy_sections
from app.chunking import chunk_text

sections = extract_all_policy_sections("policies")

chunks = chunk_text(sections)

print(f"Total sections: {len(sections)}")
print(f"Total chunks: {len(chunks)}")

for chunk in chunks[:5]:
    print("\n----------------------------")
    print(f"Document: {chunk['doc_id']}")
    print(f"Section: {chunk['section']}")
    print(f"Title: {chunk['title']}")
    print(f"Text: {chunk['text'][:200]}")
