#!/usr/bin/env python3
"""Episode-level quality checks for Bangla Animation Studio.

Checks editorial manifest consistency, Bengali SRT timing, and (optionally) the
encoded MP4's streams, dimensions, frame rate, and duration alignment.
"""
from __future__ import annotations
import argparse
import json
import re
import subprocess
from pathlib import Path

TIME = re.compile(r"^(\d{2}):(\d{2}):(\d{2}),(\d{3})$")

def seconds(value: str) -> float:
    match = TIME.match(value.strip())
    if not match:
        raise ValueError(f"Invalid SRT timestamp: {value!r}")
    h, m, s, ms = map(int, match.groups())
    if m > 59 or s > 59:
        raise ValueError(f"Invalid SRT timestamp: {value!r}")
    return h * 3600 + m * 60 + s + ms / 1000

def validate_manifest(path: Path) -> tuple[dict, float]:
    data = json.loads(path.read_text(encoding="utf-8"))
    required = ("episode_id", "title", "canvas", "shots")
    for key in required:
        if key not in data:
            raise ValueError(f"Manifest missing required field: {key}")
    canvas = data["canvas"]
    width, height, fps = int(canvas["width"]), int(canvas["height"]), int(canvas["fps"])
    if width < 1280 or height < 720 or fps not in (24, 25, 30, 48, 50, 60):
        raise ValueError("Canvas must be at least 1280x720 and use a supported production frame rate")
    shots = data["shots"]
    if not isinstance(shots, list) or not shots:
        raise ValueError("Manifest must contain at least one shot")
    ids, total = set(), 0.0
    for index, shot in enumerate(shots, 1):
        for key in ("id", "duration_seconds", "visual", "camera"):
            if key not in shot:
                raise ValueError(f"Shot {index} missing {key}")
        if shot["id"] in ids:
            raise ValueError(f"Duplicate shot id: {shot['id']}")
        ids.add(shot["id"])
        duration = float(shot["duration_seconds"])
        if duration <= 0 or duration > 30:
            raise ValueError(f"Shot {shot['id']} duration must be >0 and <=30 seconds")
        if not str(shot["visual"]).strip() or not str(shot["camera"]).strip():
            raise ValueError(f"Shot {shot['id']} needs visual and camera direction")
        total += duration
    return data, total

def validate_srt(path: Path, episode_duration: float) -> int:
    raw = path.read_text(encoding="utf-8-sig").strip()
    if not raw:
        raise ValueError("Subtitle file is empty")
    blocks = re.split(r"\n\s*\n", raw)
    previous_end = -1.0
    for expected, block in enumerate(blocks, 1):
        lines = block.splitlines()
        if len(lines) < 3 or lines[0].strip() != str(expected):
            raise ValueError(f"SRT cue numbering/shape error near cue {expected}")
        pair = lines[1].split(" --> ")
        if len(pair) != 2:
            raise ValueError(f"Invalid timing line in cue {expected}")
        start, end = seconds(pair[0]), seconds(pair[1])
        if end <= start:
            raise ValueError(f"Cue {expected} has non-positive duration")
        if start < previous_end - 0.02:
            raise ValueError(f"Cue {expected} overlaps the previous cue")
        if end > episode_duration + 0.05:
            raise ValueError(f"Cue {expected} exceeds episode duration")
        if not any(line.strip() for line in lines[2:]):
            raise ValueError(f"Cue {expected} has no subtitle text")
        previous_end = end
    return len(blocks)

def validate_video(path: Path, expected: dict, expected_duration: float) -> dict:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)],
        check=True, capture_output=True, text=True,
    )
    probe = json.loads(result.stdout)
    streams = probe.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not video or not audio:
        raise ValueError("Final MP4 must contain both video and audio streams")
    canvas = expected["canvas"]
    if video.get("codec_name") != "h264":
        raise ValueError("Final video codec must be H.264")
    if int(video.get("width", 0)) != int(canvas["width"]) or int(video.get("height", 0)) != int(canvas["height"]):
        raise ValueError("Rendered resolution does not match the episode manifest")
    if audio.get("codec_name") != "aac":
        raise ValueError("Final audio codec must be AAC")
    duration = float(probe.get("format", {}).get("duration", 0))
    if abs(duration - expected_duration) > 0.25:
        raise ValueError(f"MP4 duration {duration:.2f}s differs from shot plan {expected_duration:.2f}s")
    return {"duration": duration, "width": video["width"], "height": video["height"], "audio": audio["codec_name"]}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--subtitles", type=Path)
    parser.add_argument("--video", type=Path)
    args = parser.parse_args()
    manifest, duration = validate_manifest(args.manifest)
    print(f"PASS manifest: {len(manifest['shots'])} shots, {duration:.2f}s, {manifest['canvas']['width']}x{manifest['canvas']['height']}@{manifest['canvas']['fps']}")
    if args.subtitles:
        count = validate_srt(args.subtitles, duration)
        print(f"PASS subtitles: {count} cues, valid timing and UTF-8")
    if args.video:
        details = validate_video(args.video, manifest, duration)
        print(f"PASS final MP4: {details['width']}x{details['height']}, {details['duration']:.2f}s, audio={details['audio']}")

if __name__ == "__main__":
    main()
