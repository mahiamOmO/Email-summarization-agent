import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agent import summarize_email

app = FastAPI(title="Email Summarization Agent API")

frontend_origins = [
    origin.strip().rstrip("/")
    for origin in os.getenv(
        "FRONTEND_ORIGINS",
        "https://email-summarization-agent-frontend.vercel.app,http://localhost:5500,http://127.0.0.1:5500,http://localhost:3000,http://127.0.0.1:3000",
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=frontend_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class EmailRequest(BaseModel):
    email: str


@app.get("/")
def health_check():
    return {"status": "ok", "service": "email-summarization-agent"}


@app.post("/summarize")
def summarize(req: EmailRequest):
    if not req.email.strip():
        raise HTTPException(status_code=400, detail="email cannot be empty.")

    return summarize_email(req.email)