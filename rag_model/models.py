from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, AutoModelForCausalLM
import torch, accelerate
import requests
import json


DEFAULT_SYSTEM_PROMPT = """

    You are an intelligent and helpful AI assistant. 
    Use the context provided by the user to answer their questions clearly, 
    but do not repeat the context verbatim in your response.
    Always give complete answers, you should not end your response abruptly.

"""


class FlanLLM:

    def __init__(self):

        self.tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-large")
        self.model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-large")
        self.limit = 100


    def formatAnswer(self, answer):
        return answer



# class LLamaLLM:

#     def __init__(self):

#         self.tokenizer = AutoTokenizer.from_pretrained("meta-llama/Llama-3.1-8B-Instruct")
#         self.tokenizer.pad_token = self.tokenizer.eos_token
#         self.model = AutoModelForCausalLM.from_pretrained(
#             "meta-llama/Llama-3.1-8B-Instruct",
#             device_map="auto",                 # Automatically splits across GPU/CPU
#             offload_folder="offload_llama",   # Disk offloading folder (must be writable)
#             torch_dtype=torch.float16
#         )
#         self.model.config.pad_token_id = self.tokenizer.pad_token_id
#         self.limit = 200

#     def formatAnswer(self, answer):
#         return answer.split("<|assistant|>\n")[-1].strip()



class LLamaLLM:
    
    def __init__(self, model_name="llama3", endpoint="http://localhost:11434/api/chat"):
        self.model_name = model_name
        self.endpoint = endpoint
        self.limit = 200  # We can change token count if needed


    def query(self, context, user_query, system_prompt=DEFAULT_SYSTEM_PROMPT):
        headers = {"Content-Type": "application/json"}
        
        # Combine context and query into one user message
        combined_prompt = f"Context:\n{context}\n\nQuery:\n{user_query}"

        payload = {
            "model": self.model_name,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": combined_prompt}
            ],
            "stream": True
        }

        response = requests.post(self.endpoint, json=payload, headers=headers, stream=True)

        if response.status_code != 200:
            raise RuntimeError(f"Ollama query failed: {response.text}")

        collected = []
        for line in response.iter_lines():
            if line:
                try:
                    chunk = json.loads(line.decode("utf-8"))
                    content = chunk.get("message", {}).get("content")
                    if content:
                        collected.append(content)
                except Exception as e:
                    print("Error decoding chunk:", e)

        return "".join(collected)
        
    
    
    
    
    def formatAnswer(self, answer):
        return answer.strip()





class MasterModel():

    def __init__(self):

        self.LLAMA = LLamaLLM()

        self.MODEL_LIST = [self.LLAMA]