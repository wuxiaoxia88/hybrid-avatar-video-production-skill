#!/usr/bin/env python3
"""Prepend a silent static cover to a finished video without desynchronizing content."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path
from typing import Any


def run(command: list[str], *, capture: bool = True) -> subprocess.CompletedProcess[bytes]:
    result = subprocess.run(command, capture_output=capture, check=False)
    if result.returncode != 0:
        stderr = result.stderr.decode("utf-8", errors="replace") if result.stderr else ""
        raise RuntimeError(stderr.strip() or f"command failed: {command[0]}")
    return result


def probe(media: Path) -> dict[str, Any]:
    result = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_streams",
            "-show_format",
            "-of",
            "json",
            str(media),
        ]
    )
    return json.loads(result.stdout.decode("utf-8"))


def parse_rate(value: str) -> float:
    return float(Fraction(value)) if value and value != "0/0" else 0.0


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def integrate_cover(cover: Path, source: Path, output: Path, duration: float) -> dict[str, Any]:
    if duration <= 0:
        raise ValueError("cover duration must be positive")
    if not cover.is_file():
        raise FileNotFoundError(f"cover not found: {cover}")
    if not source.is_file():
        raise FileNotFoundError(f"source video not found: {source}")

    source_probe = probe(source)
    video = next((item for item in source_probe["streams"] if item.get("codec_type") == "video"), None)
    audio = next((item for item in source_probe["streams"] if item.get("codec_type") == "audio"), None)
    if not video or not audio:
        raise ValueError("source must contain both video and audio streams")

    fps = parse_rate(video.get("avg_frame_rate") or video.get("r_frame_rate") or "0/0")
    if fps <= 0:
        raise ValueError("source frame rate is unavailable")
    sample_rate = int(audio.get("sample_rate") or 48000)
    channels = int(audio.get("channels") or 1)
    channel_layout = "mono" if channels == 1 else "stereo"
    output_channels = 1 if channels == 1 else 2
    source_duration = float(source_probe.get("format", {}).get("duration") or 0)

    output.parent.mkdir(parents=True, exist_ok=True)
    temporary_handle = tempfile.NamedTemporaryFile(
        prefix=f".{output.name}.", suffix=".tmp.mp4", dir=output.parent, delete=False
    )
    temporary = Path(temporary_handle.name)
    temporary_handle.close()
    try:
        filter_complex = (
            f"[0:v]trim=duration={duration},setpts=PTS-STARTPTS,format=yuv420p[coverv];"
            "[1:v]setpts=PTS-STARTPTS,format=yuv420p[mainv];"
            "[coverv][mainv]concat=n=2:v=1:a=0[v];"
            f"anullsrc=channel_layout={channel_layout}:sample_rate={sample_rate},"
            f"atrim=duration={duration},asetpts=PTS-STARTPTS[covera];"
            f"[1:a]aresample={sample_rate},aformat=channel_layouts={channel_layout},"
            "asetpts=PTS-STARTPTS[maina];"
            "[covera][maina]concat=n=2:v=0:a=1[a]"
        )
        run(
            [
                "ffmpeg",
                "-y",
                "-loop",
                "1",
                "-framerate",
                f"{fps:.6f}",
                "-t",
                str(duration),
                "-i",
                str(cover),
                "-i",
                str(source),
                "-filter_complex",
                filter_complex,
                "-map",
                "[v]",
                "-map",
                "[a]",
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "16",
                "-profile:v",
                "high",
                "-level",
                "4.2",
                "-pix_fmt",
                "yuv420p",
                "-r",
                f"{fps:.6f}",
                "-g",
                str(round(fps * 2)),
                "-keyint_min",
                str(round(fps)),
                "-sc_threshold",
                "0",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-ar",
                str(sample_rate),
                "-ac",
                str(output_channels),
                "-movflags",
                "+faststart",
                str(temporary),
            ],
        )
        run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-xerror",
                "-i",
                str(temporary),
                "-map",
                "0",
                "-f",
                "null",
                "-",
            ]
        )
        output_probe = probe(temporary)
        output_duration = float(output_probe.get("format", {}).get("duration") or 0)
        tolerance = max(0.1, 2 / fps)
        if abs(output_duration - (source_duration + duration)) > tolerance:
            raise RuntimeError(
                f"delivery duration mismatch: {output_duration:.3f} vs "
                f"{source_duration + duration:.3f}"
            )
        os.replace(temporary, output)
    finally:
        temporary.unlink(missing_ok=True)

    return {
        "ok": True,
        "output": str(output.resolve()),
        "coverSeconds": duration,
        "sourceDurationSeconds": source_duration,
        "deliveryDurationSeconds": output_duration,
        "sha256": sha256_file(output),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cover", required=True, type=Path)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--duration", type=float, default=0.6)
    args = parser.parse_args()
    try:
        report = integrate_cover(args.cover, args.source, args.output, args.duration)
    except (OSError, ValueError, RuntimeError, json.JSONDecodeError) as exc:
        report = {"ok": False, "errors": [str(exc)]}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
