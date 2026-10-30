from bs4 import BeautifulSoup
import requests
from urllib.parse import urljoin


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

# To extract content from website
def extract_website_details(url , need):
    if need not in ("content", "links"):
        return "Error: need must be content or links"

    try:
        response = requests.get(url , headers=headers , timeout = 15) # To call that website using get and headers above  , timeout so request dont wait forever    
        response.raise_for_status() # Raises HTTPError for 4xx and 5xx
    except requests.exceptions.Timeout:
        return "Error :- Time runned out !"
    except requests.exceptions.HTTPError as e:
        status = e.response.status_code
        return f"Error: Website returned HTTP {status}."
    except requests.exceptions.RequestException as e:
        return f"Error :- {e}"    
  
    soup = BeautifulSoup(response.content , "html.parser") # To parse that content from html

    if (need == "content"):
        title = "No title Found !"
        if (soup.title):
            title = soup.title.string

        irrelevant = ["script" , "style" , "img" , "input" , "link" , "base" , "nav" , "footer" , "form" , "canvas" , "noscript"] # Tags not needed for summary
        if (soup.body):
            for tag in irrelevant:
                for i in soup.body.find_all(tag): # Find all in the body
                    i.decompose()
            text = soup.body.get_text(separator = "\n" , strip = True) # To get relevant text separated by new line and stripping empty space
        else:
            text = "No text found !"
        return (title + "\n\n" + text)[:10000] # Just for limiting (no need if llama was not there)

    if (need == "links"):
        links = []
        for i in soup.find_all("a"): # For all anchor tags
            if (i.get("href")): # If link is available
                full_url = urljoin(url , i.get("href"))    
                links.append(full_url)

        return links

# summary = extract_website_details("https://www.codewithharry.com/notes" , "content")    
# summary1 = extract_website_details("https://www.codewithharry.com/notes" , "links")    
# print(summary)
# print(summary1)
