import os  
from dotenv import load_dotenv
from openai import OpenAI  
from pathlib import Path
import sys
import gradio as gr

scrapper_path = Path(__file__).resolve().parent.parent / "Utilities"
sys.path.insert(0, str(scrapper_path))
from scrapper import extract_website_details

load_dotenv("../../config.env" , override=True) # If existing data we replce it
ollama_api_key = os.getenv("LLAMA_API_KEY")
gemini_api_key = os.getenv("GEMINI_API_KEY")
OLLAMA_BASE_URL = "http://localhost:11434/v1" # This is from our localhost as we downloaded it
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
ollama = OpenAI(base_url=OLLAMA_BASE_URL , api_key=ollama_api_key) # we mentioned it above
gemini = OpenAI(base_url = GEMINI_BASE_URL , api_key = gemini_api_key)
ollama_model = "llama3.2:3b"   
gemini_model = "gemini-3.6-flash"

# To get all content and links from website to make its brochure
system_prompt_brochure = """
    You are a hardworking , mature and a humorous assistant who prepares a company brochure suitable for people who want to know more about a particular website.
    You analyze several relevant pages and respond in markdown.
    Include title , details of company motto , career and jobs , culture and all you can find from the details given.
    Don't invent new details , if not provided in content just avoid that points.
"""

user_prompt_brochure = """
    Here are the contents of its landing page and other relevant pages ,
    use this information to build a short brochure of the company in markdown without code blocks.\n\n
"""

def website_contents(url):
    content = extract_website_details(url , "content")
    links = extract_website_details(url , "links")
    for i in links:
        data = extract_website_details(i , "content")
        content += data
    content = content[:5000]
    return content 

def msg5(url):
    return [{"role" : "system" , "content" : system_prompt_brochure} , {"role" : "user" , "content" : user_prompt_brochure + website_contents(url)}]   

def create_brochure(url , provider):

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
        response = provider.chat.completions.create(model = model , messages = msg5(url) , stream = True , timeout= 500) 
        result = ""
        for i in response:
            chunk = i.choices[0].delta.content or '' 
            result += chunk
            yield result
    except Exception as e:
        yield f"Error {e}"

# create_brochure("https://www.bbc.com/news")        
# create_brochure("https://ballondor.com/")

with gr.Blocks() as demo:
    
    gr.Markdown("Prepare Company Brochure")

    result = gr.Textbox(label = "Company Details" , lines = 10 , placeholder = "How is the company?" , interactive = False)

    with gr.Column():
        url = gr.Textbox(label = "Company Url" , lines = 1 , placeholder = "https://www.google.com")
        provider = gr.Dropdown(["ollama" , "gemini"] , label = "Provider" , value = "ollama")

    btn = gr.Button("Prepare Brochure !")

    btn.click(
        fn = create_brochure ,
        inputs = [url , provider] ,
        outputs = result
    )

    gr.Examples(
        examples = [
            ["https://www.bbc.com/news" , "gemini"] ,
            ["https://ballondor.com/" , "ollama"] ,
            ["https://www.amazon.in/" , "gemini"]
        ] ,
        inputs = [url , provider]
    )

demo.launch(inbrowser=True)    