# OctFactBot

An AI-powered fact assistant that answers questions using a curated fact database, citing sources with direct links to a scrollable fact page for manual verification. Mostly to avoid hallucinations and unverifable info. Designed to demonstrate usefulness for a larger project.

## Quick Start (Local)

### Prerequisites
- Python 3.10+
- A DeepSeek API key (or any OpenAI-compatible API key)

### Setup

1. **Configure your API key**
   
   Copy `.env.example` to `.env` and set your API key:
   ```
   AI_API_URL=https://api.deepseek.com/v1
   AI_API_KEY=sk-your-key-here
   AI_MODEL=deepseek-chat
   ```

2. **Run the app**
   
   Double-click `run.bat` — it will:
   - Create a Python virtual environment (`.venv/`)
   - Install dependencies
   - Start the server at `http://localhost:8000`