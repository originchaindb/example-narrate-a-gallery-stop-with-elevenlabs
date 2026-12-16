"""Preview in a sandbox. External connections require an explicit command-line flag."""
from pathlib import Path
import os
import re
import sys
import json
from urllib.parse import urlsplit
import httpx
from originchain import Client
from run import QUESTIONS

def required(name):
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit("Set " + name + " using a secret manager or a private shell.")
    return value


def get(url, **options):
    response = httpx.get(url, timeout=20, follow_redirects=False, **options)
    if not response.is_success:
        raise SystemExit(f"Service returned HTTP {response.status_code}. Check permissions and endpoint.")
    return response.json()


with Client.from_env() as db:
    selected = db.sql.run(QUESTIONS[1]).rows

script = ". ".join(r["body"] for r in selected)
print("Review the exact text before sending", script)
if sys.argv[1:] == ["--speak"] and script:
    voice = required("ELEVENLABS_VOICE_ID")
    if not re.fullmatch("[A-Za-z0-9_-]+", voice):
        raise SystemExit("Invalid voice identifier")
    target = Path("preview.mp3")
    if target.exists():
        raise SystemExit("Move your previous preview.mp3 before generating another.")
    response = httpx.post(f"https://api.elevenlabs.io/v1/text-to-speech/{voice}",
                          headers={"xi-api-key": required("ELEVENLABS_API_KEY")},
                          json={"text": script, "model_id": "eleven_multilingual_v2"},
                          follow_redirects=False, timeout=60)
    if not response.is_success or "audio/" not in response.headers.get("content-type", ""):
        raise SystemExit(f"No audio. Check the voice, quota and permissions. HTTP {response.status_code}")
    target.write_bytes(response.content)
    print("Saved a local preview", target)
