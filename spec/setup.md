# DocMind — Setup & Run

## Prerequisites
- Python 3.9+
- pip

## Installation

```bash
# 1. Clone the repo
git clone <your-repo-url>
cd docmind

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up environment variables
cp .env.example .env
# Edit .env and add your Groq API key
```

## Environment Variables
Create a `.env` file in the project root:

```dotenv
LITELLM_MODEL=groq/llama-3.1-8b-instant
GROQ_API_KEY=your_groq_api_key_here
```

Get a free Groq API key at: https://console.groq.com/keys

## Running the Server

```bash
# From the project root (docmind/)
uvicorn backend.main:app --port 8000 --host 0.0.0.0
```

Then open your browser at:
```
http://localhost:8000
```

## Switching LLM
Change only the `.env` file — no code changes needed:

```dotenv
# Groq (fast, free tier available)
LITELLM_MODEL=groq/llama-3.1-8b-instant

# OpenAI
LITELLM_MODEL=gpt-4o-mini
OPENAI_API_KEY=sk-...

# Anthropic
LITELLM_MODEL=claude-3-haiku-20240307
ANTHROPIC_API_KEY=sk-ant-...

# Local Ollama (no API key needed)
LITELLM_MODEL=ollama/llama3
```

## Usage
1. Open `http://localhost:8000`
2. Upload a PDF or TXT file via drag-and-drop or click
3. Wait for indexing to complete (shows chunk count)
4. Type your question and press Enter or click Send
5. Answer streams in real time with source citations

## Notes
- First run downloads the embedding model (~90MB) — this is normal
- Documents reset on server restart (in-memory storage)
- Re-upload your file after restarting the server
- Do NOT open `index.html` directly in browser — always use `http://localhost:8000`
