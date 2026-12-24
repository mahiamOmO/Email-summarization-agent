# Email-summarization-agent

## Backend connection

The frontend sends `POST /summarize` with a JSON body containing `email`.
Set `API_BASE_URL` in `Frontend/index.html` to the deployed backend URL.

The backend reads `GEMINI_API_KEY` and `FRONTEND_ORIGINS` from its environment.
`FRONTEND_ORIGINS` is a comma-separated list of allowed frontend origins, such as
the Vercel deployment URL and local development URLs. Do not commit API keys.

To run the backend locally from `Backend`:

```powershell
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```