from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agent import summarize_email

app = FastAPI(title="Email Summarization Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class EmailRequest(BaseModel):
    email_text: str


@app.get("/")
def health_check():
    return {"status": "ok", "service": "email-summarization-agent"}


@app.post("/summarize")
def summarize(req: EmailRequest):
    if not req.email_text.strip():
        raise HTTPException(status_code=400, detail="email_text cannot be empty.")

    try:
        result = summarize_email(req.email_text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))