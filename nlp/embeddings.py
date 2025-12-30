from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_text(text: str) -> np.ndarray:
    return model.encode(text)

def aggregate_embeddings(texts):
    vectors = model.encode(texts)
    return np.mean(vectors, axis=0)
