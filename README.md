# MindBridge 🧠
**AI-Powered Mental Health Companion**

MindBridge is a full-stack application providing empathetic AI chat and mood tracking.

## Quick Start

### 1. Backend (API & AI)
We have added a convenience script to start the server easily.

**Prerequisites:**
- API Keys set in `backend/.env` (`GROQ_API_KEY`)
- `pip install -r backend/requirements.txt`

**Run:**
```bash
# Run manually
cd backend && uvicorn app.main:app --reload
```
*Server runs at: http://localhost:8000*

### 2. Frontend (UI)
The Next.js dashboard and chat interface.

**Run:**
```bash
cd frontend
npm run dev
```
*App runs at: http://localhost:3000*

## Features
- **Llama 3 Chat**: Fast, supportive conversations via Groq API.
- **Emotion Detection**: Hybrid analysis (VADER + Transformers) to track mood trends.
- **Crisis Detection**: Safety system to flag high-risk inputs.
- **Dashboard**: Real-time visualization of your emotional journey.
