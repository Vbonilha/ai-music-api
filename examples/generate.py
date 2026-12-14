"""Example client: request a music clip and save it to disk."""
import sys
import requests

API_URL = "http://localhost:8000"


def main():
    description = sys.argv[1] if len(sys.argv) > 1 else "calm forest with distant rain"
    style = sys.argv[2] if len(sys.argv) > 2 else "ambient"
    output = sys.argv[3] if len(sys.argv) > 3 else "clip.mp3"

    styles = requests.get(f"{API_URL}/styles").json()["styles"]
    print(f"Available styles: {styles}")

    print(f'\nGenerating: "{description}" [{style}]...')
    resp = requests.post(
        f"{API_URL}/generate",
        json={"description": description, "style": style},
        timeout=60,
    )
    resp.raise_for_status()

    with open(output, "wb") as f:
        f.write(resp.content)
    print(f"Saved → {output}  ({len(resp.content):,} bytes)")


if __name__ == "__main__":
    main()
