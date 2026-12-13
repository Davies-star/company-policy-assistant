
from sentence_transformers import SentenceTransformer


# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(chunks):

    # Include the section title and policy text
    texts = [
        f"{chunk['title']}\n{chunk['text']}"
        for chunk in chunks
    ]

    # Convert the text into numerical vectors
    embeddings = model.encode(texts)

    # Return embeddings as a Python list
    return embeddings.tolist()
