import os  
from dotenv import load_dotenv
from openai import OpenAI  
from Utilities.scrapper import extract_website_details
import json

load_dotenv("config.env" , override=True) # If existing data we replce it
api_key = os.getenv("LLAMA_API_KEY")
OLLAMA_BASE_URL = "http://localhost:11434/v1" # This is from our localhost as we downloaded it
ollama = OpenAI(base_url=OLLAMA_BASE_URL , api_key=api_key) # we mentioned it above
Model = "llama3.2:3b"    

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

def create_brochure(url):
    response = ollama.chat.completions.create(model = Model , messages = msg5(url) , stream = True) # This stream is for typewriter effect -- we get output in chunks 
    result = ""
    for i in response:
        chunk = i.choices[0].delta.content or '' 
        print(chunk , end = "" , flush = True)
        result += chunk

# create_brochure("https://www.bbc.com/news")        
create_brochure("https://ballondor.com/")