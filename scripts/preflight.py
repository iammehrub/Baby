"""Check pipeline readiness without revealing secret values."""
from __future__ import annotations

import json
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "project.json"

OPTIONAL_SECRETS = {
    "GEMINI_API_KEY": "Optional script/storyboard assistance",
    "HF_TOKEN": "Optional Hugging Face access",
}
YOUTUBE_SECRETS = {
    "YOUTUBE_CLIENT_ID": "YouTube OAuth client ID",
    "YOUTUBE_CLIENT_SECRET": "YouTube OAuth client secret",
    "YOUTUBE_REFRESH_TOKEN": "YouTube upload refresh token",
}


def present(name: str) -> bool:
    return bool(os.environ.get(name, "").strip())


def main() -> int:
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    print("Kids YouTube Automation — preflight")
    print(f"Target: {config['target_videos_per_week']} videos/week")
    print(
        "Duration: "
        f"{config['target_duration_seconds']['minimum']}–"
        f"{config['target_duration_seconds']['maximum']} seconds"
    )
    print(f"FFmpeg available: {'yes' if shutil.which('ffmpeg') else 'no'}")
    print("Mode: preflight only (generation/upload disabled)")

    for name, purpose in OPTIONAL_SECRETS.items():
        print(f"{name}: {'configured' if present(name) else 'not configured'} — {purpose}")

    yt_ready = all(present(name) for name in YOUTUBE_SECRETS)
    print(f"YouTube OAuth bundle: {'complete' if yt_ready else 'incomplete'}")
    if not yt_ready:
        print("YouTube upload remains disabled. Do not add credentials until the pilot is approved.")

    print("Preflight completed. No external API was called and no video was generated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
