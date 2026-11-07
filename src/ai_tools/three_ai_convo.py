import os   
from dotenv import load_dotenv 
from openai import OpenAI 


load_dotenv("../../config.env" , override=True) 

# The base urls
openrouter_url = "https://openrouter.ai/api/v1"
ollama_url = "http://localhost:11434/v1" # This is from our localhost as we downloaded it

# The API keys
openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
llama_api_key = os.getenv("LLAMA_API_KEY")

# Check keys
if (all([openrouter_api_key , llama_api_key])):
    print("ALL API KEYs found !")
else:
    print("Some API KEYs are missing !")    

# Model information
openrouter = OpenAI(base_url = openrouter_url , api_key = openrouter_api_key) 
ollama = OpenAI(base_url = ollama_url , api_key = llama_api_key) 

# Model names 
openrouter_for_workflow = "recursive/flint-v1.0:free"
openrouter_for_china = "dots-studio/dots-3-note-preview:free"
llama_for_workflow = "llama3.2:3b"    


# 3 AI's speaking with each other
system_prompt_flint = """
    You are a Pessimistic person who is very argumentative; you disagree with anything in the conversation and you challenge everything with proof in a snarky way.
"""

system_prompt_china = """
    You are a Realistic person who is very argumentative; you disagree and agree in the conversation only if proper facts are present in humorous way.
"""

system_prompt_llama = """
    You are a Optimistic person who is rarely argumentative; you agree with anything in the conversation but try to prove your point in a loving way.
"""
conversation = [
    {"flint": "Hi! Football is not greater than other sports."},
    {"china": "Hi , All sports are same."},
    {"llama": "Real Madrid is the best! Their history and fighting spirit are incredible."}
]

def call_openrouter_flint(conversation):
    messages = [{"role": "system", "content": system_prompt_flint}]

    for msg in conversation:
        if "flint" in msg:
            role = "assistant"
            content = msg["flint"]
        else:
            role = "user"
            content = list(msg.values())[0]
        messages.append({"role": role, "content": content})

    response = openrouter.chat.completions.create(model=openrouter_for_workflow, messages=messages)
    answer = response.choices[0].message.content
    print("\nI am Flint :- " , answer)
    conversation.append({"flint": answer})
    return conversation

def call_openrouter_china(conversation):
    messages = [{"role": "system", "content": system_prompt_china}]

    for msg in conversation:
        if "china" in msg:
            role = "assistant"
            content = msg["china"]
        else:
            role = "user"
            content = list(msg.values())[0]
        messages.append({"role": role, "content": content})

    response = openrouter.chat.completions.create(model=openrouter_for_china, messages=messages)
    answer = response.choices[0].message.content
    print("\nI am china :- " , answer)
    conversation.append({"china": answer})
    return conversation

def call_llama(conversation):
    messages = [{"role": "system", "content": system_prompt_llama}]

    for msg in conversation:
        if "llama" in msg:
            role = "assistant"
            content = msg["llama"]
        else:
            role = "user"
            content = list(msg.values())[0]
        messages.append({"role": role, "content": content})

    response = ollama.chat.completions.create(model=llama_for_workflow, messages=messages)
    answer = response.choices[0].message.content
    print("\nI am llama :- " , answer)
    conversation.append({"llama": answer})
    return conversation

for i in range (2):
    print(f"\n--- Round {i+1} ---")
    call_openrouter_flint(conversation)
    call_openrouter_china(conversation)
    call_llama(conversation)