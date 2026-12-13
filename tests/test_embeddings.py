
from app.document_processor import extract_all_policy_sections
from app.chunking import chunk_text
from app.embeddings import generate_embeddings

sections = extract_all_policy_sections("policies")
chunks = chunk_text(sections)
embeddings = generate_embeddings(chunks)

print("Number of chunks:", len(chunks))
print("Number of embeddings:", len(embeddings))
print("Vector dimensions:", len(embeddings[0]))
print("First embedding:", embeddings[0][:5])
