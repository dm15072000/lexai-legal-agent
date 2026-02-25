"""
LexAI - FastAPI Server
"""

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import uvicorn
import os
import sys

sys.path.append(os.path.dirname(__file__))
from backend.agent import run_query

app = FastAPI(title="LexAI - Legal AI Agent", version="1.0.0")

# Static files & templates
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")
templates = Jinja2Templates(directory="frontend/templates")


class QueryRequest(BaseModel):
    query: str


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/api/query")
async def query_agent(body: QueryRequest):
    if not body.query.strip():
        return JSONResponse({"error": "Query cannot be empty."}, status_code=400)
    try:
        result = run_query(body.query)
        return {"result": result}
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)


@app.get("/health")
async def health():
    return {"status": "ok", "model": "groq/llama-3.3-70b-versatile"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="localhost", port=8000, reload=True)
