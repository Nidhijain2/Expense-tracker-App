# Expense Tracker — MCP + OpenAI + Flask + React

A chat-based expense tracker showcasing MCP (Model Context Protocol) server integration with OpenAI function calling.

## Architecture

```
React (Vercel) → Flask (Render) → OpenAI GPT-4o → MCP Server (IBM Code Engine) → PostgreSQL (Neon)
```

## Setup

### 1. Backend (Flask on Render)

```bash
cd backend
pip install -r requirements.txt
```

Create `.env` from `.env.example` and fill in values.

```bash
python app.py   # local dev
```

### 2. Frontend (React on Vercel)

```bash
cd frontend
npm install
```

Create `.env` from `.env.example`:
```
VITE_API_URL=http://localhost:5000   # local dev
```

```bash
npm run dev
```

## Deployment

| Service | Platform | Env vars needed |
|---|---|---|
| PostgreSQL | Neon | — |
| Flask backend | Render | All vars from .env.example |
| React frontend | Vercel | VITE_API_URL |
| MCP server | IBM Code Engine | Already deployed |

### Render (Flask)
- Connect GitHub repo
- Root directory: `backend`
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Add all env vars from `.env.example`

### Vercel (React)
- Connect GitHub repo
- Root directory: `frontend`
- Framework: Vite
- Add `VITE_API_URL=https://your-render-app.onrender.com`
