#!/usr/bin/env python3
"""Generate one complete Bengali speaker turn with the local Mithi v2 Flash model."""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text-file", required=True, type=Path, help="UTF-8 text for one complete speaker turn")
    parser.add_argument("--out", required=True, type=Path, help="Output WAV path")
    parser.add_argument("--model-dir", type=Path, default=ROOT / "models" / "mithi-v2-flash")
    parser.add_argument("--voice", default="anirban", choices=[
        "satvik", "anirban", "nakul", "vasant", "siddhant",
        "charvi", "ahana", "vaidehi", "malini", "jahnavi"
    ])
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--device", choices=["cpu", "cuda"], default="cpu")
    parser.add_argument("--skip-normalize", action="store_true")
    args = parser.parse_args()

    text_path = args.text_file.resolve()
    model_dir = args.model_dir.resolve()
    output = args.out.resolve()
    run_py = model_dir / "run.py"
    if not text_path.is_file():
        print("ERROR: text file not found: " + str(text_path), file=sys.stderr)
        return 2
    text = text_path.read_text(encoding="utf-8").strip()
    if not text:
        print("ERROR: text file is empty.", file=sys.stderr)
        return 2
    if not run_py.is_file():
        print("ERROR: Mithi model files are not installed at " + str(model_dir), file=sys.stderr)
        print("Run scripts/setup_free_stack.ps1 with -InstallMithi.", file=sys.stderr)
        return 2
    if args.threads < 1:
        print("ERROR: --threads must be at least 1.", file=sys.stderr)
        return 2

    try:
        import torch
        torch.set_num_threads(args.threads)
        sys.path.insert(0, str(model_dir))
        from run import Mithi

        tts = Mithi(device=args.device)
        audio = tts.synthesize(text, lang="bn", voice=args.voice)
        output.parent.mkdir(parents=True, exist_ok=True)
        raw_output = output.with_name(output.stem + ".raw.wav")
        tts.save(audio, str(raw_output))

        if args.skip_normalize:
            raw_output.replace(output)
        else:
            if not shutil.which("ffmpeg"):
                print("ERROR: FFmpeg is required to normalize the TTS WAV.", file=sys.stderr)
                return 3
            subprocess.run([
                "ffmpeg", "-y", "-v", "error", "-i", str(raw_output),
                "-af", "loudnorm=I=-18:TP=-2:LRA=7",
                "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(output)
            ], check=True)
            raw_output.unlink(missing_ok=True)

        print("Created " + str(output))
        print("One speaker turn saved as a continuous WAV.")
        print("Listen through the full file: pronunciation and sentence-level intonation still need review.")
        return 0
    except Exception as exc:
        print("TTS generation failed: " + str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
