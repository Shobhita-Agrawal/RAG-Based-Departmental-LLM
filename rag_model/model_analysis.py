from qdrant_folder.qdrant import Qdrant
from rag_model.models import LLamaLLM


class ResponseGeneration:
    
    def __init__(self, query, qdrant: Qdrant, model: LLamaLLM, temperature, limit):
        self.query = query
        self.qdrant = qdrant
        self.model = model
        self.temperature = temperature
        self.token_limit = limit
        self.LLAMA_BOT_TAG = "<|assistant|>"
        self.EOT = "<|eot_id|>"
        self.BOS = "<|begin_of_text|>"
    
    def format_message(self, messages):
        """
        Optionally format messages to resemble the pretraining template of llama3
        """
        prompt = [self.BOS]
        for msg in messages:
            role_tag = f"<|{msg['role']}|>"
            prompt.append(role_tag)
            prompt.append(msg["content"])
            prompt.append(self.EOT)
        prompt.append(self.LLAMA_BOT_TAG)
        return "\n".join(prompt)
        
    def answer_query(self, query, topk, dept, user_id, CONFIDENCE: float):
        
        similarity_scores = list()
        
        try:
            results = self.qdrant.qdrantRetrive(query, topk, dept, user_id)
        except Exception as e:
            return f"Sorry, your role is not in our system.\n\n{e}"

        if len(results.points) < 1:
            print('F.E.N.T Error')
            return 'You do not have permission to access these files'

        chunk_tuples = []
        for pt in results:
            for entry in pt[1]:
                chunk_tuples.append((entry.vector, entry.payload['filename'], entry.payload['text'], entry.score))

        context_docs = [text for _, _, text, _ in chunk_tuples]

        print("Retrieved chunks by priority:")
        for i, (_, fname, chunk, score) in enumerate(chunk_tuples):
            print(f"{i+1}. File: {fname}\n   Similarity Score: {round(score, 4)}\n   Chunk: {chunk.strip()}...\n")
            similarity_scores.append(round(score, 4))

        # Optional: use confidence as a metric
        distances = [1 - score for *_, score in chunk_tuples]
        retrieval_conf = sum(1 / (1 + d) for d in distances) / len(distances) if distances else 0



        #check if confidence is high enough:
        try:
            average_score = sum(similarity_scores) / len(similarity_scores)
            
            
            
            if average_score < CONFIDENCE:
                message = f'======================================= Score Entry eXception ======================================='
                raise Exception(message)
            
            
            
        except Exception as e:
            
            print(f'{e}\nCONFIDENCE SCORE: {average_score}\n{e}')
            return f'I do not have enough information to answer your question.'
            
        
        
        
        
        context = "\n\n".join(context_docs)

        # Simple formatted prompt with system + context + user query
        messages = [
            {
                "role": "system",
                "content": (
                "You are an intelligent and helpful AI assistant. "
                "Use the context provided by the user to answer their questions clearly, "
                "but do not repeat the context verbatim in your response."
                "Always give complete answers, you should not end your response abruptly."
                )
            },
            {
                "role": "user",
                "content": f"Context:\n{context}"
            },
            {
                "role": "user",
                "content": f"Query:\n{query}"
            }
            ]

        # Format into one prompt string
        prompt = self.format_message(messages)

        # Query the OllamaAPI
        try:
            output = self.model.query(context, prompt, query)
            return output
        
        
        except Exception as e:
            return f"[Ollama LLAMA Error] Failed to generate response: {e}"
