# SpaceServer (Flask + Uvicorn + Docker)

This repository contains a small Flask app (wrapped as ASGI) that fetches NASA's Astronomy Picture of the Day (APOD) and serves an HTML view and a JSON endpoint. The app is intended to be served with `uvicorn` and can be run via Docker / Docker Compose.

Required environment variable
- `NASA_API_KEY` — your NASA API key (store in a `.env` file or provide to Docker Compose via `env_file`).

Quick start (local, without Docker)

1. Create a `.env` file in the project root (or export `NASA_API_KEY`):

```bash
cp .env.example .env
# edit .env and put your key
```

2. Install dependencies and run (using `uv` package manager):

```bash
# Install uv if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# Sync dependencies (creates venv automatically)
uv sync
source .venv/bin/activate
python app.py
```

The app will be available at `http://localhost:8000`.

Run with Docker Compose

1. Copy `.env.example` to `.env` and fill in `NASA_API_KEY`.
2. Build and run:

```bash
docker compose up --build
```

The API will be available on `http://localhost:8000` and `http://localhost:8000/api/apod` for JSON.
