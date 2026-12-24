
import random
import numpy as np

from datasets import load_dataset
from sentence_transformers import SentenceTransformer


class NPL:
    def __init__(
        self,
        hf_dataset="Royal-lobster/10001-Science-Facts",
        embedding_model="sentence-transformers/all-MiniLM-L6-v2"
    ):
        print("Loading dataset...")

        dataset = load_dataset(hf_dataset)
        self.facts = dataset["train"]

        print("Loading embedding model...")

        self.model = SentenceTransformer(embedding_model)

        self.texts = self.facts["text"]

        print("Generating embeddings...")

        self.embeddings = self.model.encode(
            self.texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=True
        )

        print("NPL is ready!")

    def predict(self, interests, top_k=5):
        query_embedding = self.model.encode(
            interests,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        similarities = np.dot(
            self.embeddings,
            query_embedding
        )

        top_indices = np.argsort(similarities)[::-1][:top_k]

        results = []

        for index in top_indices:
            results.append({
                "text": self.texts[index],
                "category": self.facts[index]["category"],
                "source": self.facts[index]["source_url"],
                "similarity": float(similarities[index])
            })

        return results

    def random_fact(self, interests, top_k=5):
        results = self.predict(interests, top_k)

        return random.choice(results)
