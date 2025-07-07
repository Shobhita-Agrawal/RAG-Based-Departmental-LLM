# snax.ai Rag Project

snax.ai internal project. This project aims to create a CORSAIR company wide RAG LLM that acts as an intelligent AI assistant that has direct access to revelant company data (per the access of the user).

# Prerequisites
This project requires that an instance of LLama3 is running locally on Ollama (via port 11434)

Please install Ollama on your machine then running the following commands in your terminal (FOR ALL PLATFORMS):


first make sure Ollama is open on the appropriate port
- ```ollama serve```

Then localize an instance of LLama3
- ```ollama run llama3```
*after the model is installed and running press **CTRL + A CTRL + D***


## How to Run (Locally)

snax is built on python 3.12.3 but any 3.12.X version of python will be suffcient. 

Here is how to run locally (warning all accounts made on openwebUI and chat history is saved locally and cannot be transfered to another machine)

Step 1: Create a python virtual env with python 3.12.X

Step 2: Clone this repo

Step 3: ```pip install -r requirements.txt```

////FOR UNIX SYSTEMS\\\\\

Intermediary Step: ```chmod +x api_start.sh openweb_start.sh```

Step 4: Make sure your python environment is active before you run the following:

If you are on a system that supports .sh (bash scripts) simply execute the two files (order is not important) ```api_start.sh``` and ```openweb_start.sh``` **THESE SCRIPTS MUST BE RUNNING CONCURRENTLY**

If you are not using a bash system (Windows and or Mac):

- ```uvicorn model_api:app --host 0.0.0.0 --port 8000```
- ```open-webui serve``` 

Once both scripts are fully initialized and running concurrently the model will be available to access through the front-end interface at ```localhost:8080```
