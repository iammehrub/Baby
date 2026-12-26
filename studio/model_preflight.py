#!/usr/bin/env python3
"""Check local prerequisites before downloading large AI models."""
from __future__ import annotations

import json
import platform
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def gpu_rows() -> list[dict]:
    if not shutil.which("nvidia-smi"):
        return []
    result = subprocess.run(
        ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"],
        check=False, capture_output=True, text=True
    )
    if result.returncode != 0:
        return []
    rows = []
    for line in result.stdout.splitlines():
        parts = [item.strip() for item in line.split(",")]
        if len(parts) >= 2:
            try:
                rows.append({"name": parts[0], "vram_gb": round(float(parts[1]) / 1024, 1)})
            except ValueError:
                continue
    return rows


def main() -> int:
    config_path = ROOT / "config" / "ai_video_providers.json"
    json.loads(config_path.read_text(encoding="utf-8"))
    gpus = gpu_rows()
    max_vram = max((gpu["vram_gb"] for gpu in gpus), default=0.0)
    disk_gb = shutil.disk_usage(ROOT).free / (1024 ** 3)
    node = shutil.which("node")
    node_text = "not installed"
    node_major = 0
    if node:
        version = subprocess.run([node, "--version"], capture_output=True, text=True, check=False).stdout.strip()
        node_text = version or "installed (version unknown)"
        try:
            node_major = int(version.lstrip("v").split(".")[0])
        except (ValueError, IndexError):
            node_major = 0

    print("Baby local model preflight")
    print("OS: " + platform.platform())
    print("Python: " + platform.python_version())
    print("Free disk: " + str(round(disk_gb, 1)) + " GB")
    print("Node.js: " + node_text + (" (OpenBone compatible)" if node_major >= 20 else " (OpenBone needs Node 20+)"))
    if gpus:
        for gpu in gpus:
            print("GPU: " + gpu["name"] + " — " + str(gpu["vram_gb"]) + " GB VRAM")
    else:
        print("GPU: no NVIDIA GPU detected by nvidia-smi")
    print("")
    print("Readiness:")
    print("OpenBone: " + ("READY TO INSTALL" if node_major >= 20 else "needs Node.js 20 or newer"))
    print("Mithi v2 Flash: CPU inference is supported; performance depends on CPU/RAM.")
    print("Wan 2.2 TI2V-5B 720p: " + ("hardware threshold met" if max_vram >= 24 else "not recommended locally; official example recommends 24 GB VRAM"))
    print("LTX-2.5: " + ("hardware threshold met" if max_vram >= 32 and disk_gb >= 100 else "not recommended locally; docs require 32 GB VRAM and 100 GB free disk"))
    print("")
    print("This check reports prerequisites only. It does not download or run any model.")
    print("ComfyUI models must be installed separately and tested with a real workflow.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
