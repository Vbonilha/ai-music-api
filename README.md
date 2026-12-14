# ai-music-api

> Generate royalty-free music clips from text descriptions via REST API, powered by Google Lyria.

Describe the mood or scene. Pick a style. Get back an MP3. Built for developers who need drop-in background audio for videos, games, and apps.

---

## Endpoints

| Method | Path        | Description                                   |
|--------|-------------|-----------------------------------------------|
| GET    | `/health`   | Liveness check                                |
| GET    | `/styles`   | List available style presets with descriptors |
| POST   | `/generate` | Generate a music clip → returns `audio/mpeg`  |

Interactive docs available at **`/docs`** (Swagger UI) and **`/redoc`** after starting the server.

---

## Generate request

```json
POST /generate
{
  "description": "tense chase through a neon city at night",
  "style": "electronic"
}
```

Returns an MP3 file directly in the response body.

---

## Styles

| Style       | Character                                        |
|-------------|--------------------------------------------------|
| `ambient`   | Atmospheric, calm, background                    |
| `cinematic` | Orchestral, dramatic, film score                 |
| `lofi`      | Relaxed lo-fi hip hop, study beats               |
| `electronic`| Synth, modern, upbeat                            |
| `acoustic`  | Folk, natural, warm, guitar                      |
| `jazz`      | Smooth, cool, instrumental piano and bass        |

---

## Setup

```bash
git clone https://github.com/Vbonilha/ai-music-api.git
cd ai-music-api
python -m venv .venv && .venv\Scripts\activate   # Windows
pip install -r requirements.txt
cp .env.example .env   # add GEMINI_API_KEY
uvicorn main:app --reload
```

Server runs at `http://localhost:8000`. Open `/docs` for the interactive UI.

---

## Quick test

```bash
python examples/generate.py "peaceful mountain lake at dawn" ambient output.mp3
```

---

## Architecture

```
POST /generate
      │
      ▼
  generator.py
    ├── builds prompt: style descriptor + user description
    └── calls Google Lyria (lyria-3-clip-preview)
            │
            ▼
        audio/mpeg bytes → HTTP response
```

---

## Stack

- **Python 3.11+** / FastAPI 0.115 / Uvicorn
- **Google Lyria** via Gemini API — AI music generation
- **Pydantic v2** — request validation and schema

---

## License

MIT
