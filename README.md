# AI-Powered Python Projects

A collection of two Python-based AI applications powered by locally running Llama 3.2 through Ollama.

## 1. AI-Powered Company Brochure Generator
A tool that generates company brochures from a website URL. It scrapes website content and relevant links, extracts information about company culture, mission, careers, products, and more, then uses Llama 3.2 to generate a concise Markdown brochure.

**Tech Stack:** Python, Web Scraping, BeautifulSoup4, Ollama, Llama 3.2 (3B), OpenAI Python SDK

## 2. Personal AI Tutor
An interactive AI tutor that answers questions, explains technical concepts with real-world examples, and maintains conversation context using chat history.

**Tech Stack:** Python, Ollama, Llama 3.2 (3B), OpenAI Python SDK

## Setup

```bash
pip install ollama openai python-dotenv requests beautifulsoup4
ollama pull llama3.2:3b
```

**Note:** Both applications use locally hosted Llama models through Ollama. Website extraction may be limited by scraping restrictions, JavaScript-rendered content, and input length limits.