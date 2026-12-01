# AI-Powered Company Brochure Generator

A Python-based Generative AI application that creates professional company brochures from website URLs using **Llama 3.2 (3B)** running locally through Ollama or **gemini-3.6-flash**.

The application scrapes company websites, extracts relevant information such as company culture, mission, products, services, and careers, and uses an LLM to generate a concise, structured Markdown brochure.

## Features
- Scrapes company websites and extracts relevant content.
- Identifies useful links and company information.
- Uses Llama 3.2 or gemini-3.6-flash to generate context-based brochures.
- Produces structured Markdown output.
- Uses gradio for interface

## Tech Stack
- **Language:** Python
- **Web Scraping:** BeautifulSoup4
- **LLM:** Llama 3.2 (3B) , gemini-3.6-flash
- **Local Model Runtime:** Ollama

## How It Works

1. Accepts a company website URL as input.
2. Scrapes website content and relevant links.
3. Extracts useful company information.
4. Passes the collected content to Llama 3.2 or gemini-3.6-flash.
5. Generates a concise company brochure in Markdown format.

## Future Improvements
- Support PDF brochure generation.
- Improve website crawling and content extraction.
- Add customizable brochure templates.
