import json
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


def build_index():
    with open("catalog.json", "r", encoding="utf-8") as f:
        catalog = json.load(f)

    model = SentenceTransformer("all-MiniLM-L6-v2")

    documents = []

    for item in catalog:
        text = f"""
Name: {item.get('name','')}
Description: {item.get('description','')}
Job Levels: {', '.join(item.get('job_levels', []))}
Categories: {', '.join(item.get('keys', []))}
Languages: {', '.join(item.get('languages', []))}
"""
        documents.append(text)

    embeddings = model.encode(
        documents,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    embeddings = embeddings.astype("float32")

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    faiss.write_index(index, "faiss.index")

    with open("documents.pkl", "wb") as f:
        pickle.dump(catalog, f)

    print("Index built successfully!")


if __name__ == "__main__":
    build_index()