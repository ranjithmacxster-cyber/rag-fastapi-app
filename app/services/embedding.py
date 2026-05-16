from sentence_transformers import SentenceTransformer

# Load once (important!)
model = SentenceTransformer("all-MiniLM-L6-v2")

def generate_embeddings(chunks: list[str]):
    embeddings = model.encode(chunks, show_progress_bar=True)
    return embeddings