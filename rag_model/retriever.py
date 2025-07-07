

class CustomRetriever:
    def __init__(self, docs, index, encoder, filenames):
        self.docs = docs
        self.index = index
        self.encoder = encoder
        self.filenames = filenames

    def retrieve(self, query, top_k):
        query_embedding = self.encoder.encode([query], convert_to_tensor=True)
        if query_embedding is None or len(self.docs) == 0:
            return [], [], []

        distances, I = self.index.search(query_embedding.cpu().numpy(), top_k)
        chunks = [self.docs[i] for i in I[0]]
        files = [self.filenames[i] for i in I[0]]
        dists = distances[0]

        ranked = list(zip(chunks, files, dists))
        ranked.sort(key=lambda x: x[2])

        chunk_tuples = [(chunk, filename) for chunk, filename, _ in ranked]
        return chunk_tuples, dists, ranked
