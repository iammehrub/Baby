#!/usr/bin/env python3
"""Run an exported ComfyUI API workflow against a local ComfyUI server."""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any

import requests


def replace_tokens(value: Any, prompt: str, image_name: str | None, seed: int) -> Any:
    if isinstance(value, dict):
        return {key: replace_tokens(item, prompt, image_name, seed) for key, item in value.items()}
    if isinstance(value, list):
        return [replace_tokens(item, prompt, image_name, seed) for item in value]
    if value == "__BABY_SEED__":
        return seed
    if isinstance(value, str):
        value = value.replace("__BABY_PROMPT__", prompt)
        if image_name is not None:
            value = value.replace("__BABY_IMAGE__", image_name)
        return value
    return value


def upload_image(session: requests.Session, base_url: str, path: Path) -> str:
    with path.open("rb") as handle:
        response = session.post(
            base_url + "/upload/image",
            files={"image": (path.name, handle)},
            data={"type": "input", "overwrite": "true"},
            timeout=120,
        )
    response.raise_for_status()
    data = response.json()
    name = data.get("name")
    if not name:
        raise RuntimeError("ComfyUI image upload did not return a filename.")
    subfolder = data.get("subfolder", "")
    return (subfolder + "/" if subfolder else "") + name


def collect_outputs(entry: dict) -> list[dict]:
    outputs = entry.get("outputs", {})
    found = []
    for node in outputs.values():
        if not isinstance(node, dict):
            continue
        for kind in ("images", "videos", "gifs", "audio"):
            items = node.get(kind, [])
            if isinstance(items, list):
                for item in items:
                    if isinstance(item, dict) and item.get("filename"):
                        found.append({**item, "kind": kind})
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workflow", required=True, type=Path, help="ComfyUI API-format workflow JSON")
    parser.add_argument("--prompt", required=True, help="Scene prompt")
    parser.add_argument("--base-url", default="http://127.0.0.1:8188")
    parser.add_argument("--input-image", type=Path, help="Optional reference image for image-to-video")
    parser.add_argument("--seed", type=int, default=260126)
    parser.add_argument("--timeout", type=int, default=1800)
    parser.add_argument("--poll", type=float, default=2.0)
    parser.add_argument("--out", type=Path, default=Path("output/ai-video"))
    args = parser.parse_args()

    workflow_path = args.workflow.resolve()
    if not workflow_path.is_file():
        parser.error("Workflow file not found: " + str(workflow_path))
    if args.input_image and not args.input_image.is_file():
        parser.error("Input image not found: " + str(args.input_image))

    base_url = args.base_url.rstrip("/")
    session = requests.Session()
    try:
        check = session.get(base_url + "/system_stats", timeout=10)
        check.raise_for_status()
    except requests.RequestException as exc:
        print("ERROR: ComfyUI is not reachable at " + base_url)
        print("Start ComfyUI locally, then retry. Details: " + str(exc))
        return 2

    workflow = json.loads(workflow_path.read_text(encoding="utf-8"))
    image_name = upload_image(session, base_url, args.input_image.resolve()) if args.input_image else None
    workflow = replace_tokens(workflow, args.prompt, image_name, args.seed)
    response = session.post(
        base_url + "/prompt",
        json={"prompt": workflow, "client_id": "baby-animation-studio"},
        timeout=60,
    )
    response.raise_for_status()
    prompt_id = response.json().get("prompt_id")
    if not prompt_id:
        raise RuntimeError("ComfyUI did not return a prompt_id.")
    print("Queued ComfyUI job: " + prompt_id)

    deadline = time.monotonic() + args.timeout
    entry = None
    while time.monotonic() < deadline:
        history_response = session.get(base_url + "/history/" + prompt_id, timeout=30)
        history_response.raise_for_status()
        history = history_response.json()
        entry = history.get(prompt_id)
        if entry and entry.get("outputs"):
            break
        time.sleep(max(0.5, args.poll))

    if not entry or not entry.get("outputs"):
        print("ERROR: timed out waiting for ComfyUI output. Job remains in ComfyUI history: " + prompt_id)
        return 3

    outputs = collect_outputs(entry)
    if not outputs:
        print("ERROR: ComfyUI job completed without downloadable image/video/audio outputs.")
        return 4

    args.out.mkdir(parents=True, exist_ok=True)
    saved = []
    for item in outputs:
        response = session.get(
            base_url + "/view",
            params={
                "filename": item["filename"],
                "subfolder": item.get("subfolder", ""),
                "type": item.get("type", "output"),
            },
            stream=True,
            timeout=180,
        )
        response.raise_for_status()
        destination = args.out / Path(item["filename"]).name
        with destination.open("wb") as handle:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    handle.write(chunk)
        saved.append(str(destination))
    print("Saved outputs:")
    for path in saved:
        print(" - " + path)
    print("Human visual review is required before adding a clip to an episode.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
