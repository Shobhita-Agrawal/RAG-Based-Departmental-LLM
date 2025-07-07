from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware



import os
import sys
from dotenv import load_dotenv

load_dotenv()

MAIN_PATH = os.getenv('MAIN_PATH')
sys.path.append(MAIN_PATH)


from rag_model.rag_main import MainModel
from TestData.insert import FileTag

app = FastAPI()

from fastapi import FastAPI, Request
from pydantic import BaseModel
from typing import List, Dict
import time
import uuid

app = FastAPI()

MODEL_NAME = "snax.ai"

Model = MainModel()

Label = FileTag()

CONFIDENCE = 0.3


@app.get("/v1/models")
def get_models():
    return {
        "data": [
            {
                "id": MODEL_NAME,
                "object": "model",
                "owned_by": "user",
                "permission": []
            }
        ],
        "object": "list"
    }




def rag_pipeline(question: str, user_id: str) -> str:
    
    #sanity check for user id
    print(f'[User: {user_id}] Query: {question}')
    
    ans = Model.make_query(question, user_id, CONFIDENCE)
    
    return ans



class Message(BaseModel):
    role: str
    content: str



class ChatRequest(BaseModel):
    model: str
    messages: List[Message]


#The following 
@app.post("/v1/chat/completions")
async def chat(request: Request, chat_request: ChatRequest):
    
    
    # print the dummy API key
    auth = request.headers.get("authorization", "")
    print("Authorization:", auth)  # This will be: "Bearer sk-fakeapikey123"
    
    user_id = "anonymous"
    if auth.lower().startswith("bearer "):
        user_id = auth.split(" ", 1)[1]  # e.g. "sk-fakeapikey123"
    

    user_input = next((m.content for m in reversed(chat_request.messages) if m.role == "user"), "")
    
    response_text = f"{rag_pipeline(user_input, user_id)}" 


    #Please no one change this format as it is the fixed schema JSON for openweb
    return {
        "id": f"chatcmpl-{uuid.uuid4().hex}",
        "object": "chat.completion",
        "created": int(time.time()),
        "model": chat_request.model,
        "choices": [
            {
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": response_text
                },
                "finish_reason": "stop"
            }
        ]
    }
    
    
