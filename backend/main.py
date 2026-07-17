import sys
from pathlib import Path

# Ensure the project root is on sys.path so 'backend' package is importable
_project_root = Path(__file__).resolve().parent.parent
if str(_project_root) not in sys.path:
    sys.path.insert(0, str(_project_root))

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, FileResponse

from backend.config import settings
from backend.facts import load_facts
from backend.models import ChatRequest, ChatResponse
from backend.ai_client import get_ai_response

app = FastAPI(title="OctFactBot")

# Determine paths
BACKEND_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BACKEND_DIR.parent / "frontend"
STATIC_DIR = FRONTEND_DIR


@app.get("/api/health")
async def health():
    return {"status": "ok"}


@app.get("/api/facts")
async def get_facts():
    facts = load_facts()
    return facts


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    response_text, citations = get_ai_response(request.message, history=request.history)
    return ChatResponse(response=response_text, citations=citations)


@app.get("/", response_class=HTMLResponse)
async def index():
    index_path = FRONTEND_DIR / "index.html"
    if not index_path.exists():
        return HTMLResponse("<h1>Frontend not found</h1>", status_code=404)
    return HTMLResponse(index_path.read_text(encoding="utf-8"))


@app.get("/facts", response_class=HTMLResponse)
async def facts_page():
    facts_path = FRONTEND_DIR / "facts.html"
    if not facts_path.exists():
        return HTMLResponse("<h1>Facts page not found</h1>", status_code=404)
    return HTMLResponse(facts_path.read_text(encoding="utf-8"))


@app.get("/static/{filename}")
async def static_files(filename: str):
    file_path = STATIC_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404)
    return FileResponse(file_path)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True,
    )
