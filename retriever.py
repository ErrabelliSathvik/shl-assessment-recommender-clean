import os
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

if not os.path.exists("faiss.index") or not os.path.exists("documents.pkl"):
    from embed import build_index
    build_index()

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index("faiss.index")

with open("documents.pkl", "rb") as f:
    catalog = pickle.load(f)


def retrieve(query, top_k=10):
    embedding = model.encode([query]).astype(np.float32)

    distances, indices = index.search(embedding, top_k)

    results = []

    for idx in indices[0]:
        results.append(catalog[idx])

    return results