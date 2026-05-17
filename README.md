# Local Ollama Chatbot (Backend + Frontend)

Lightweight local chatbot using Ollama for CPU-only setups. This repository contains a FastAPI backend (`backend/`) and a Next.js frontend (`frontend/`).

**Author:** Akash Pandey <akashdeep9226@gmail.com>

## Recommended model (No-GPU, Lightweight & Fast)

- **qwen3:0.6b** — small, efficient, and well-suited for CPU-only use with Ollama. It provides a good balance of latency and quality for local development without a GPU. (You can change the model in `backend/app/model.py`.)

## Quick Start

1. Backend (Python + FastAPI)

   - Create a virtual environment and install dependencies:

   ```bash
   python -m venv backend/venv
   backend\venv\Scripts\activate
   pip install -r backend/requirements.txt
   ```

   - Start Ollama (ensure you have the desired model pulled):

   ```bash
   ollama serve
   ollama pull qwen3:0.6b
   ```

   - Run the backend:

   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

2. Frontend (Next.js)

   - Install and run the frontend:

   ```bash
   cd frontend
   npm install
   npm run dev
   ```

   - Open `http://localhost:3000` in your browser.

## Notes about CPU-only usage

- Expect higher latency compared to GPU inference. Use smaller models (like `qwen3:0.6b`) and lower `num_predict`/`max_length` to reduce response time.
- If you need faster responses, consider running Ollama on a machine with a GPU or using a hosted API.

## How to push this repo to GitHub (single repo with both backend & frontend)

```bash
git init
git add .
git commit -m "Initial import: backend + frontend"
gh repo create <your-username>/<repo-name> --public --source=. --remote=origin
git push -u origin main
```

Replace `<your-username>/<repo-name>` with your GitHub repo. If you don't have `gh`, create the repo on GitHub and then add the remote:

```bash
git remote add origin https://github.com/<your-username>/<repo-name>.git
git branch -M main
git push -u origin main
```

## Files of interest

- [backend/app/model.py](backend/app/model.py) — Ollama integration and model selection
- [backend/app/main.py](backend/app/main.py) — FastAPI server
- [frontend/app/chat/page.tsx](frontend/app/chat/page.tsx) — chat UI

---
If you want, I can also add a GitHub Actions workflow that builds/tests the frontend and backend before pushing. Want that?
