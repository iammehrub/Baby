#!/usr/bin/env python3
"""Measure WAV duration, level, clipping and leading/trailing silence."""
from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
import tempfile
import wave
from array import array
from pathlib import Path


def analyse_samples(samples: array, sample_rate: int) -> dict:
    if sample_rate <= 0:
        raise ValueError("Sample rate must be positive.")
    if not samples:
        raise ValueError("Audio contains no samples.")
    peak = max(abs(value) for value in samples)
    rms = math.sqrt(sum(value * value for value in samples) / len(samples))
    clipping_count = sum(1 for value in samples if abs(value) >= 32700)
    duration = len(samples) / sample_rate
    window = max(1, int(sample_rate * 0.01))
    active_windows = []
    for start in range(0, len(samples), window):
        segment = samples[start:start + window]
        block_rms = math.sqrt(sum(value * value for value in segment) / len(segment))
        active_windows.append(block_rms >= 350)
    first_active = next((i for i, active in enumerate(active_windows) if active), len(active_windows))
    last_active = next((i for i in range(len(active_windows) - 1, -1, -1) if active_windows[i]), -1)
    leading_silence = min(duration, first_active * 0.01)
    trailing_silence = duration if last_active < 0 else min(duration, (len(active_windows) - 1 - last_active) * 0.01)

    def dbfs(value: float) -> float:
        return -120.0 if value <= 0 else 20 * math.log10(value / 32768.0)

    return {
        "duration_seconds": round(duration, 3),
        "sample_rate": sample_rate,
        "rms_dbfs": round(dbfs(rms), 2),
        "peak_dbfs": round(dbfs(peak), 2),
        "clipped_sample_percent": round(100 * clipping_count / len(samples), 5),
        "leading_silence_seconds": round(leading_silence, 3),
        "trailing_silence_seconds": round(trailing_silence, 3)
    }


def read_pcm16(path: Path) -> tuple[array, int]:
    with wave.open(str(path), "rb") as wav:
        if wav.getsampwidth() != 2 or wav.getcomptype() != "NONE":
            raise ValueError("Expected normalized 16-bit PCM WAV.")
        sample_rate = wav.getframerate()
        raw = wav.readframes(wav.getnframes())
    samples = array("h")
    samples.frombytes(raw)
    if samples.itemsize != 2:
        raise RuntimeError("This Python build does not use 16-bit signed array items.")
    if sys.byteorder != "little":
        samples.byteswap()
    return samples, sample_rate


def normalize_to_temp(source: Path) -> Path:
    if not shutil.which("ffmpeg"):
        raise RuntimeError("FFmpeg is required to inspect non-normalized audio files.")
    temp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    temp.close()
    target = Path(temp.name)
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(source),
        "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(target)
    ], check=True)
    return target


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio", type=Path)
    parser.add_argument("--max-clipped-percent", type=float, default=0.5)
    parser.add_argument("--max-edge-silence", type=float, default=1.0)
    args = parser.parse_args()
    source = args.audio.resolve()
    if not source.is_file():
        parser.error("Audio file does not exist: " + str(source))

    temp_path = None
    try:
        try:
            with wave.open(str(source), "rb") as wav:
                is_pcm16 = wav.getsampwidth() == 2 and wav.getcomptype() == "NONE" and wav.getnchannels() == 1
        except wave.Error:
            is_pcm16 = False
        inspect_path = source
        if not is_pcm16:
            temp_path = normalize_to_temp(source)
            inspect_path = temp_path

        samples, sample_rate = read_pcm16(inspect_path)
        report = analyse_samples(samples, sample_rate)
        report["source_file"] = str(source)
        print(json.dumps(report, ensure_ascii=False, indent=2))

        failed = False
        if report["duration_seconds"] < 0.2:
            print("FAIL: audio is shorter than 0.2 seconds.")
            failed = True
        if report["clipped_sample_percent"] > args.max_clipped_percent:
            print("FAIL: clipping exceeds the configured threshold.")
            failed = True
        if report["leading_silence_seconds"] > args.max_edge_silence:
            print("WARNING: long leading silence; review the first words.")
        if report["trailing_silence_seconds"] > args.max_edge_silence:
            print("WARNING: long trailing silence; review the final words.")
        if not failed:
            print("PASS: technical audio checks. This does not replace listening to the full recording.")
        return 1 if failed else 0
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError, wave.Error) as exc:
        print("FAIL: " + str(exc))
        return 2
    finally:
        if temp_path:
            temp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    raise SystemExit(main())
