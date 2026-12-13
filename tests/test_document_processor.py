
from app.document_processor import extract_all_policy_sections
from app.chunking import chunk_text


# Read all policy documents
sections = extract_all_policy_sections("policies")

print("Total sections found:", len(sections))

# Convert sections into chunks
chunks = chunk_text(sections)

print("Total chunks created:", len(chunks))

# Display the first 5 chunks
for chunk in chunks[:5]:
    print("\n----------------------------")
    print("Document:", chunk["doc_id"])
    print("Section:", chunk["section"])
    print("Title:", chunk["title"])
    print("Text:", chunk["text"][:200])


# Check how many different policy documents were found
documents = set(chunk["doc_id"] for chunk in chunks)

print("\nTotal policy documents:", len(documents))
print("Policy documents:", sorted(documents))
