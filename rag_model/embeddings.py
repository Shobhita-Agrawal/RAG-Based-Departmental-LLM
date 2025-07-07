import faiss
import numpy as np

class CreateEmbeddings:
    
    def __init__(self, embedding_model, documents: list):
        self.doc_embeddings = embedding_model.encode(documents, convert_to_tensor=False)
        self.doc_embeddings = np.array(self.doc_embeddings)

        
        self.index = faiss.IndexFlatL2(self.doc_embeddings.shape[1])
        
        #list of indexes of chunks
        self.index.add(self.doc_embeddings)