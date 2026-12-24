<div align="center">
 
<img width="100%" alt="Email Summarizer banner" src="https://capsule-render.vercel.app/api?type=waving&color=0:C2106A,100:F2469C&height=220&section=header&text=Email%20Summarizer%20%E2%9C%A8&fontSize=52&fontColor=ffffff&fontAlignY=38&desc=Long%20emails%20in.%20Clear%20actions%20out.&descAlignY=60&descSize=18" />
 
### 💌 Turn long emails into clear summaries, action items, and deadlines
 
<p>
  <a href="https://email-summarization-agent-frontend.vercel.app/"><img alt="Live App" src="https://img.shields.io/badge/🚀_Live_App-Try_it_now-E0218A?style=for-the-badge"></a>
  <a href="https://email-summarization-agent.onrender.com/"><img alt="API Health" src="https://img.shields.io/badge/💚_API-Health_Check-C2106A?style=for-the-badge"></a>
  <a href="https://github.com/mahiamOmO/Email-summarization-agent"><img alt="Source Code" src="https://img.shields.io/badge/💻_Source-Code-8B0A4F?style=for-the-badge"></a>
</p>
 
<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white">
  <img alt="Google Gemini" src="https://img.shields.io/badge/Google%20Gemini-8E75B2?logo=googlegemini&logoColor=white">
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black">
  <img alt="Vercel" src="https://img.shields.io/badge/Frontend-Vercel-000000?logo=vercel">
  <img alt="Render" src="https://img.shields.io/badge/Backend-Render-46E3B7?logo=render&logoColor=black">
</p>
 
[✨ Features](#-features) •
[📸 Preview](#-preview) •
[⚙️ How It Works](#️-how-it-works) •
[🔌 API](#-api-reference) •
[🛠️ Setup](#️-run-locally) •
[👩‍💻 Author](#-author)
 
</div>
 
---
 
## 🌸 Overview
 
**Email Summarizer** is a responsive web app powered by **Google's Gemini API**. Paste an email or upload a `.txt` file, and get a neat report with everything that matters.
 
> 📬 **Less reading, more doing.** See what happened, who needs to act, and by when.
 
---
 
## 📸 Preview
 
<div align="center">
  <img src="Frontend/screenshort.png" alt="Email Summarizer showing an email and its generated summary" width="90%">
</div>
 
---
 
## ✨ Features
 
| | Feature | Description |
| :---: | --- | --- |
| 📝 | **Smart Summary** | Condenses an email into 2-3 sentences |
| 🎯 | **Key Points** | Highlights the important details |
| ✅ | **Action Items** | Lists the tasks to complete |
| ⏰ | **Deadlines** | Pulls out due dates and time limits |
| 🚦 | **Urgency Level** | Shows how quickly the email needs attention |
| 📂 | **Flexible Input** | Accepts pasted text or a `.txt` file |
| 📤 | **Easy Export** | Copy the report or download it as `.txt` or `.json` |
| 📱 | **Responsive Design** | Works on desktop, tablet, and mobile |
| 🔐 | **Safe API Key** | The Gemini key stays on the backend |
 
---
 
## ⚙️ How It Works
 
```mermaid
flowchart LR
    A["💌 Your Email"] --> B["🎨 Frontend<br/>Vercel"]
    B -->|POST /summarize| C["⚡ FastAPI<br/>Render"]
    C --> D["🤖 Gemini<br/>2.5 Flash"]
    D --> C
    C --> B
    B --> E["📋 Summary Report"]
```
 
---
 
## 🧰 Tech Stack
 
| Layer | Technologies |
| --- | --- |
| 🎨 **Frontend** | HTML, CSS, JavaScript |
| ⚡ **Backend** | Python, FastAPI, Pydantic, Uvicorn |
| 🤖 **AI** | Google Gemini API (`gemini-2.5-flash`) |
| ☁️ **Hosting** | Vercel (frontend), Render (backend) |
 
---
 
## 🌐 Live Services
 
| Service | URL |
| --- | --- |
| 🖥️ Web App | https://email-summarization-agent-frontend.vercel.app/ |
| 💚 Health Check | https://email-summarization-agent.onrender.com/ |
| 📮 Summarize Endpoint | `POST https://email-summarization-agent.onrender.com/summarize` |
 
---
 
## 🔌 API Reference
 
| Method | Endpoint | Purpose |
| :---: | --- | --- |
| `GET` | `/` | Returns the backend health status |
| `POST` | `/summarize` | Summarizes an email |
 
**📨 Request**
 
```json
{
  "email": "Paste the email text here"
}
```
 
**📬 Response**
 
```json
{
  "summary": "A concise summary of the email.",
  "key_points": ["Important detail"],
  "action_items": ["Owner: task to complete"],
  "deadlines": ["Due date or deadline"],
  "urgency": "Low"
}
```
 
---
 
## 🛠️ Run Locally
 
### 📋 Prerequisites
 
- Python and Git
- A Google Gemini API key
 
### 1️⃣ Clone the repository
 
```bash
git clone https://github.com/mahiamOmO/Email-summarization-agent.git
cd Email-summarization-agent
```
 
### 2️⃣ Set up the backend
 
```powershell
cd Backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1    # macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```
 
### 3️⃣ Add environment variables
 
Create `Backend/.env`:
 
```env
GEMINI_API_KEY=your_gemini_api_key
FRONTEND_ORIGINS=http://localhost:5500,http://127.0.0.1:5500
```
 
### 4️⃣ Start the API
 
```powershell
python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```
 
### 5️⃣ Start the frontend
 
Open a second terminal from the project root:
 
```powershell
cd Frontend
python -m http.server 5500
```
 
🎉 Visit **http://localhost:5500**. On localhost, the frontend connects to the API at `http://127.0.0.1:8000`.
 
---
 
## 🚀 Deployment
 
<details>
<summary><b>▲ Frontend on Vercel</b></summary>
 
<br>
 
Deploy the `Frontend` directory as the project root.
 
</details>
 
<details>
<summary><b>🟢 Backend on Render</b></summary>
 
<br>
 
Create a Python web service with `Backend` as the root directory.
 
- **Build command:** `python -m pip install -r requirements.txt`
- **Start command:** `python -m uvicorn app:app --host 0.0.0.0 --port $PORT`
 
Add these environment variables:
 
```env
GEMINI_API_KEY=your_gemini_api_key
FRONTEND_ORIGINS=https://email-summarization-agent-frontend.vercel.app
```
 
</details>
 
> ⚠️ **Security:** Never commit `.env` files or expose API keys in frontend code.
 
---
 
## 👩‍💻 Author
 
<div align="center">
 
<img src="https://github.com/mahiamOmO.png" alt="Mahia Momo" width="110">
 
### **Mahia Momo**
 
<p>
  <a href="https://github.com/mahiamOmO"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-mahiamOmO-181717?style=for-the-badge&logo=github"></a>
  <a href="https://linkedin.com/in/mahiamomo12"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-mahiamomo12-0A66C2?style=for-the-badge"></a>
  <a href="mailto:mahiamomo12@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-Say_Hello-EA4335?style=for-the-badge&logo=gmail&logoColor=white"></a>
</p>
 
⭐ **If you like this project, please give it a star!** ⭐
 
<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=0:C2106A,100:F2469C&height=110&section=footer" />
 
</div>
 
