# Website Scraper & AI Summarizer

A Python tool that extracts text from websites and generates concise summaries using a locally running Llama model.

### Tech Stack
- Python, Requests, BeautifulSoup4
- Ollama, Llama 3.2 (3B)
- OpenAI Python SDK

### How It Works
1. Fetches website HTML using `requests`.
2. Extracts readable text using BeautifulSoup.
3. Removes irrelevant HTML elements.
4. Summarizes the extracted content using Llama.

### Usage

```python
summary("https://docs.python.org/3/tutorial/")
```

### Setup

```bash
pip install requests beautifulsoup4 openai ipython
ollama pull llama3.2:3b
```

**Limitations:** Some websites block scrapers, require JavaScript rendering, or contain more content than the 10,000-character extraction limit.
