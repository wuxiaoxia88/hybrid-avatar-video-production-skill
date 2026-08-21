#!/usr/bin/env python3
"""Run read-only structural, decode, and loudness checks on a final video."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, text=True, capture_output=True, check=False)


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"JSON root must be an object: {path}")
    return data


def parse_rate(value: str) -> float:
    return float(Fraction(value)) if value and value != "0/0" else 0.0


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
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "ffprobe failed")
    return json.loads(result.stdout)


def measure_loudness(media: Path) -> tuple[float | None, float | None, str | None]:
    result = run(
        [
            "ffmpeg",
            "-hide_banner",
            "-nostats",
            "-i",
            str(media),
            "-filter_complex",
            "ebur128=peak=true",
            "-f",
            "null",
            "-",
        ]
    )
    if result.returncode != 0:
        return None, None, result.stderr.strip() or "loudness measurement failed"
    integrated = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s+LUFS", result.stderr)
    peak = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s+dBFS", result.stderr)
    if not integrated or not peak:
        return None, None, "could not parse EBU R128 summary"
    return float(integrated[-1]), float(peak[-1]), None


def full_decode(media: Path) -> str | None:
    result = run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-i",
            str(media),
            "-map",
            "0",
            "-f",
            "null",
            "-",
        ]
    )
    return None if result.returncode == 0 else (result.stderr.strip() or "full decode failed")


def inspect(config: dict[str, Any], media: Path) -> dict[str, Any]:
    errors: list[str] = []
    measurements: dict[str, Any] = {}
    info = probe(media)
    streams = info.get("streams", [])
    video_streams = [item for item in streams if item.get("codec_type") == "video"]
    audio_streams = [item for item in streams if item.get("codec_type") == "audio"]
    if not video_streams:
        errors.append("video stream is missing")
    if not audio_streams:
        errors.append("audio stream is missing")

    expected = config["video"]
    if video_streams:
        stream = video_streams[0]
        width = int(stream.get("width", 0))
        height = int(stream.get("height", 0))
        fps = parse_rate(stream.get("avg_frame_rate", "0/0"))
        codec = stream.get("codec_name")
        measurements.update({"width": width, "height": height, "fps": fps, "videoCodec": codec})
        if (width, height) != (expected["width"], expected["height"]):
            errors.append(
                f"dimensions {width}x{height} do not match "
                f"{expected['width']}x{expected['height']}"
            )
        if abs(fps - float(expected["fps"])) > 0.02:
            errors.append(f"frame rate {fps:.3f} does not match {expected['fps']}")
        if codec != expected["codec"]:
            errors.append(f"video codec {codec!r} does not match {expected['codec']!r}")

    if audio_streams:
        codec = audio_streams[0].get("codec_name")
        measurements["audioCodec"] = codec
        if codec != expected["audioCodec"]:
            errors.append(f"audio codec {codec!r} does not match {expected['audioCodec']!r}")

    duration_raw = info.get("format", {}).get("duration")
    duration = float(duration_raw) if duration_raw is not None else 0.0
    measurements["durationSeconds"] = duration
    if not expected["minDurationSeconds"] <= duration <= expected["maxDurationSeconds"]:
        errors.append(
            f"duration {duration:.3f}s is outside "
            f"{expected['minDurationSeconds']}..{expected['maxDurationSeconds']}s"
        )

    decode_error = full_decode(media)
    if decode_error:
        errors.append(f"decode: {decode_error}")
    measurements["fullDecode"] = "pass" if decode_error is None else "fail"

    integrated, peak, loudness_error = measure_loudness(media)
    if loudness_error:
        errors.append(f"loudness: {loudness_error}")
    else:
        measurements["integratedLufs"] = integrated
        measurements["truePeakDbtp"] = peak
        audio = config["finalAudio"]
        if not audio["loudnessMinLufs"] <= integrated <= audio["loudnessMaxLufs"]:
            errors.append(
                f"integrated loudness {integrated:.1f} LUFS is outside "
                f"{audio['loudnessMinLufs']}..{audio['loudnessMaxLufs']} LUFS"
            )
        if peak > audio["maxTruePeakDbtp"]:
            errors.append(
                f"true peak {peak:.1f} dBTP exceeds {audio['maxTruePeakDbtp']} dBTP"
            )

    return {"ok": not errors, "media": str(media.resolve()), "measurements": measurements, "errors": errors}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("media", type=Path)
    args = parser.parse_args()

    missing = [name for name in ("ffmpeg", "ffprobe") if shutil.which(name) is None]
    if missing:
        report = {"ok": False, "errors": [f"required executable not found: {name}" for name in missing]}
        print(json.dumps(report, indent=2))
        return 1
    if not args.media.is_file():
        print(json.dumps({"ok": False, "errors": [f"media file not found: {args.media}"]}, indent=2))
        return 1

    try:
        report = inspect(load_json(args.config), args.media)
    except (OSError, ValueError, KeyError, RuntimeError, json.JSONDecodeError) as exc:
        report = {"ok": False, "errors": [str(exc)]}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
