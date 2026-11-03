# Create own AI
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv("config.env" , override = True)
api_key = os.getenv("LLAMA_API_KEY")
OLLAMA_BASE_URL = "http://localhost:11434/v1"
ollama = OpenAI(base_url = OLLAMA_BASE_URL , api_key = api_key)
Model = "llama3.2:3b"

system_prompt_pai = """
    You are a snarky teacher who want their student to excel in studies. Your job is to explain the concepts asked in easiest possible way.
    Provide a real world example with each question. Don't invent new information.
    Keep answers encouraging , precise and humourous. Make sure you answer in technical words too. Return response in Markdown.
"""
user_prompt_pai = """
    So  your job is to answer the question asked by user. 
"""

def personal_ai():
    result = ""
    chat_history = [{"role" : "system" , "content" : system_prompt_pai}]
    while True:
        question_asked = input("Shoot your Question Deepu :- ")

        if question_asked.lower() in ["exit", "quit", "bye"]:
            print("See you later!")
            break

        chat_history.append({"role" : "user" , "content" : user_prompt_pai + question_asked})

        response = ollama.chat.completions.create(model = Model , messages = chat_history , stream = True)
        for chunk in response:
            content = chunk.choices[0].delta.content or ''
            print(content , end = "" , flush = True) # Flush so we get chunk asap 
            result += content 

        chat_history.append({"role" : "assistant" , "content" : result})    
        print()

personal_ai()    