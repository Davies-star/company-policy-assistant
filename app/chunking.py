
def chunk_text(sections):
    chunks = []

    # Go through every section from the policy documents
    for section in sections:

        # Skip sections without any useful text
        if not section["text"].strip():
            continue

        chunks.append({
            "doc_id": section["doc_id"],
            "section": section["section"],
            "title": section["title"],
            "text": section["text"]
        })

    return chunks
