import base64
import os

from google import genai

_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "lyria-3-clip-preview"

STYLES: dict[str, str] = {
    "ambient":    "ambient atmospheric calm background no vocals",
    "cinematic":  "cinematic orchestral dramatic film score no vocals",
    "lofi":       "lofi hip hop relaxed chill study beats no vocals",
    "electronic": "electronic synth modern upbeat energetic no vocals",
    "acoustic":   "acoustic folk natural warm guitar instrumental",
    "jazz":       "jazz smooth cool instrumental piano bass",
}


def _build_prompt(description: str, style: str) -> str:
    base = STYLES.get(style, "")
    parts = [p for p in [base, description] if p]
    return ", ".join(parts)


def generate(description: str, style: str = "ambient") -> bytes:
    if style not in STYLES:
        raise ValueError(f"Unknown style '{style}'. Valid: {list(STYLES)}")

    prompt = _build_prompt(description, style)
    response = _client.models.generate_content(model=MODEL, contents=prompt)

    for part in response.candidates[0].content.parts:
        inline = getattr(part, "inline_data", None)
        if inline and "audio" in (inline.mime_type or ""):
            return base64.b64decode(inline.data)

    raise RuntimeError("Lyria returned no audio data — check your GEMINI_API_KEY and model access.")
