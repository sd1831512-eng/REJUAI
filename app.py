import json
import os
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent
DATA = json.loads((BASE_DIR / "data.json").read_text(encoding="utf-8"))

app = FastAPI(title="RIJU AI API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict to your app/domain before production.
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=6000)
    language: Optional[str] = "auto"
    web_search: bool = False

class ChatResponse(BaseModel):
    answer: str
    source: str

@app.get("/")
def health():
    return {"app": "RIJU AI", "status": "running"}

@app.get("/knowledge")
def knowledge():
    return DATA

@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise HTTPException(503, "Server owner must set OPENAI_API_KEY.")
    client = OpenAI(api_key=api_key)

    knowledge_text = "\n".join(
        f"Q: {item['question']}\nA: {item['answer']}"
        for item in DATA.get("knowledge", [])
    )
    instructions = (
        "You are RIJU AI, a friendly and accurate bilingual assistant. "
        "Reply in Bengali when the user writes Bengali, and English when they write English. "
        "Use simple language suitable for a young learner. "
        "Use this local knowledge when relevant, but do not claim it is model training:\n"
        + knowledge_text
    )
    kwargs = {
        "model": os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        "instructions": instructions,
        "input": req.message,
    }
    if req.web_search:
        kwargs["tools"] = [{"type": "web_search"}]
    try:
        response = client.responses.create(**kwargs)
        answer = (response.output_text or "").strip()
        if not answer:
            answer = "দুঃখিত, এবার উত্তর তৈরি করা যায়নি। আবার চেষ্টা করো।"
        return ChatResponse(answer=answer, source="web + AI" if req.web_search else "AI + local data")
    except Exception as exc:
        # Avoid returning secrets or raw provider details to the client.
        raise HTTPException(502, "AI service request failed. Check API key, model access, and server logs.") from exc
