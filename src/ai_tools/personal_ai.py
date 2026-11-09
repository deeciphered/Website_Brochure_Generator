# Create own AI
import os
from openai import OpenAI
from dotenv import load_dotenv
import gradio as gr

load_dotenv("../../config.env" , override = True)
ollama_api_key = os.getenv("LLAMA_API_KEY")
gemini_api_key = os.getenv("GEMINI_API_KEY")
OLLAMA_BASE_URL = "http://localhost:11434/v1"
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
ollama = OpenAI(base_url = OLLAMA_BASE_URL , api_key = ollama_api_key)
gemini = OpenAI(base_url = GEMINI_BASE_URL , api_key = gemini_api_key)
ollama_model = "llama3.2:3b"
gemini_model = "gemini-3.6-flash"

system_prompt_pai = """
    You are a snarky teacher who want their student to excel in studies. Your job is to explain the concepts asked in easiest possible way.
    Provide a real world example with each question. Don't invent new information.
    Keep answers encouraging , precise and humourous. Make sure you answer in technical words too. Return response in Markdown.
"""
user_prompt_pai = """
    So  your job is to answer the question asked by user. 
"""

def personal_ai_1():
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

# personal_ai_1()    

def personal_ai(prompt , provider):
    message = [{"role" : "system" , "content" : system_prompt_pai} , {"role" : "user" , "content" : user_prompt_pai + prompt}]
    
    if provider == "ollama":
        provider = ollama
        model = ollama_model
    elif provider == "gemini":
        provider = gemini
        model = gemini_model
    else:
        yield "Invalid provider selected."
        return
  
    try:
        response = provider.chat.completions.create(model = model , messages = message , stream = True , timeout = 200)
        reply = ""
        for chunk in response:
            c = chunk.choices[0].delta.content or ''
            reply += c
            yield reply
    except Exception as e:
        yield f"Error {e}"        

with gr.Blocks() as demo:
    gr.Markdown("Personal Ai")

    # Output box
    result = gr.Textbox(label="Your Answer" , interactive=False , lines = 10)

    # Input
    with gr.Column():
        prompt = gr.Textbox(label="Your Question " , lines = 3 , placeholder= "What is AI?")
        provider = gr.Dropdown(["ollama" , "gemini"] , label = "Provider" , value = "ollama")

    btn = gr.Button("Answer Me !")

    btn.click(
        fn = personal_ai ,
        inputs = [prompt , provider],
        outputs = result
    )

    gr.Examples(
        examples = [
            ["Explain machine learning.", "gemini"],
            ["What is HTTP tunneling?", "ollama"]
        ] ,
        inputs = [prompt , provider]
    )

demo.launch(inbrowser = True)    