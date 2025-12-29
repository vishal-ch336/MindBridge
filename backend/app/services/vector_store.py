from typing import List, Dict

class VectorStore:
    def __init__(self):
        self.store = []

    def add_document(self, text: str, metadata: Dict):
        # In real app, generate embedding here
        self.store.append({"text": text, "metadata": metadata})

    def search(self, query: str, limit: int = 3) -> List[Dict]:
        # Mock search: simple keyword matching for prototype
        results = []
        words = query.lower().split()
        for doc in self.store:
            score = 0
            for word in words:
                if word in doc["text"].lower():
                    score += 1
            if score > 0:
                results.append(doc)
        
        # Sort by score
        return sorted(results, key=lambda x: x.get('score', 0), reverse=True)[:limit]

vector_store = VectorStore()
