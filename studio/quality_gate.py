#!/usr/bin/env python3
"""Validate a rendered studio smoke-test MP4 using ffprobe."""
import json
import subprocess
import sys
from pathlib import Path

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python studio/quality_gate.py <video.mp4>")
    video = Path(sys.argv[1])
    if not video.is_file() or video.stat().st_size < 20_000:
        raise SystemExit("FAIL: output file missing or unexpectedly small")
    probe = subprocess.run([
        "ffprobe", "-v", "error", "-show_streams", "-show_format",
        "-of", "json", str(video)
    ], check=True, capture_output=True, text=True)
    data = json.loads(probe.stdout)
    streams = data.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not v:
        raise SystemExit("FAIL: no video stream")
    if not a:
        raise SystemExit("FAIL: no audio stream")
    width, height = int(v.get("width", 0)), int(v.get("height", 0))
    fps = v.get("r_frame_rate", "0/1")
    duration = float(data.get("format", {}).get("duration", 0))
    if width < 640 or height < 360:
        raise SystemExit(f"FAIL: resolution too small: {width}x{height}")
    if duration < 2.5:
        raise SystemExit(f"FAIL: duration too short: {duration:.2f}s")
    if v.get("codec_name") != "h264":
        raise SystemExit(f"FAIL: expected H.264, got {v.get('codec_name')}")
    print(f"PASS: {video} | {width}x{height} | {fps} fps | {duration:.2f}s | audio={a.get('codec_name')}")
    print("NOTE: smoke test validates render/encode/mux only; it does not validate Bengali TTS or final animation quality.")

if __name__ == "__main__":
    main()
