import os

from dotenv import load_dotenv

load_dotenv()  # must run before music.generator is imported (client uses env vars at module level)

from fastapi import FastAPI, HTTPException  # noqa: E402
from fastapi.responses import Response  # noqa: E402

from music.generator import STYLES, generate  # noqa: E402
from music.schemas import ErrorResponse, GenerateRequest, StylesResponse  # noqa: E402

app = FastAPI(
    title="AI Music API",
    description=(
        "Generate royalty-free music clips from text descriptions "
        "using Google Lyria. Drop-in audio for videos, games, and apps."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)


@app.get("/health", tags=["meta"])
def health():
    return {"status": "ok"}


@app.get("/styles", response_model=StylesResponse, tags=["meta"])
def list_styles():
    return StylesResponse(
        styles=list(STYLES.keys()),
        descriptions={k: v for k, v in STYLES.items()},
    )


@app.post(
    "/generate",
    tags=["music"],
    response_class=Response,
    responses={
        200: {"content": {"audio/mpeg": {}}, "description": "MP3 audio clip"},
        422: {"model": ErrorResponse},
        500: {"model": ErrorResponse},
    },
)
def generate_music(req: GenerateRequest):
    try:
        audio = generate(req.description, req.style)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

    return Response(
        content=audio,
        media_type="audio/mpeg",
        headers={"Content-Disposition": 'attachment; filename="clip.mp3"'},
    )
