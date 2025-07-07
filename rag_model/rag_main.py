import os
import sys

MAIN_PATH = os.getenv('MAIN_PATH')

sys.path.append(MAIN_PATH)


from rag_model.parse_data import Conversion
#from rag_model.embeddings import CreateEmbeddings
#from rag_model.retriever import CustomRetriever
from rag_model.model_analysis import ResponseGeneration
from rag_model.models import MasterModel
from qdrant_folder.qdrant import Qdrant
from Classifiers.departments import Department
from ACL.key import Key
from TestData.insert import FileTag


from sentence_transformers import SentenceTransformer
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

class MainModel:
    
    def __init__(self):
        #Hyperparameters
        self.perchunk = 2
        self.topk = 5
        self.temperature = 0.2


        #model selection
        self.EMBEDDING_MODEL = SentenceTransformer("all-mpnet-base-v2")
        self.VECTOR_LENGTH = 768

        #Tokenizer
        self.MODELS = MasterModel()
        self.LLM = self.MODELS.LLAMA
        self.LIMIT = self.LLM.limit
        


        # self.TOKENIZER = self.MODELS.LLAMA.tokenizer
        # self.MODEL = self.MODELS.LLAMA.model
        # self.LIMIT = self.MODELS.LLAMA.limit


        #mode

        MAIN_PATH = os.getenv("MAIN_PATH")


        Label = FileTag().Label

        df = Label.get_frame()

        self.vecdb = Qdrant(self.EMBEDDING_MODEL, self.VECTOR_LENGTH, MAIN_PATH)

        Conversion(self.perchunk, self.vecdb, df) 


    def make_query(self, query: str, user_id: str, CONFIDENCE: float):
        
        if query == 'exit':
            return None
        
        if query == 'clear':
            print(f'\n' * 70)



        KeyAuth = Key()
        
        Model = ResponseGeneration(
            query, 
            
            self.vecdb, 
            
            self.LLM, 
            
            self.temperature, 
            
            self.LIMIT
        )



        user_department, user_role = KeyAuth.decrypt(user_id) 
        user_role = f"{user_department}-{user_role}"

        answer = Model.answer_query(query, self.topk, user_department, user_role, CONFIDENCE)

        formattedAnswer = self.MODELS.LLAMA.formatAnswer(answer)

        print(f'\n\n ================= MODEL ANSWER: ======================\n\n' + formattedAnswer)
        
        return formattedAnswer