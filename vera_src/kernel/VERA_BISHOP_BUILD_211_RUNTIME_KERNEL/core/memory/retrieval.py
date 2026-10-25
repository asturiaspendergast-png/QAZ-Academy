class MemoryRetriever:
    def __init__(self, store):
        self.store = store

    def search(self, query, limit=5):
        q = str(query).lower()
        scored = []
        for item in self.store.all():
            text = str(item.content).lower()
            score = sum(1 for token in q.split() if token in text)
            if score:
                scored.append((score, item))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [item for _, item in scored[:limit]]
