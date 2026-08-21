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


def run_bytes(command: list[str]) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(command, capture_output=True, check=False)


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


def first_frame_is_keyframe(media: Path) -> bool:
    result = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-read_intervals",
            "%+0.1",
            "-show_frames",
            "-show_entries",
            "frame=key_frame,best_effort_timestamp_time",
            "-of",
            "json",
            str(media),
        ]
    )
    if result.returncode != 0:
        return False
    frames = json.loads(result.stdout).get("frames", [])
    return bool(frames and int(frames[0].get("key_frame", 0)) == 1)


def rgb_frame(source: Path, width: int, height: int, *, seconds: float | None = None) -> bytes:
    command = ["ffmpeg", "-v", "error"]
    if seconds is not None:
        command.extend(["-ss", f"{seconds:.3f}"])
    command.extend(
        [
            "-i",
            str(source),
            "-frames:v",
            "1",
            "-vf",
            f"scale={width}:{height},format=rgb24",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    result = run_bytes(command)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.decode("utf-8", errors="replace").strip())
    return result.stdout


def cover_similarity(media: Path, cover: Path, width: int, height: int, seconds: float) -> float:
    actual = rgb_frame(media, width, height, seconds=seconds)
    expected = rgb_frame(cover, width, height)
    if not actual or len(actual) != len(expected):
        raise RuntimeError("could not compare integrated cover frame")
    absolute_error = sum(abs(left - right) for left, right in zip(actual, expected))
    return 1 - absolute_error / len(actual) / 255


def silent_intro_reaches(media: Path, seconds: float) -> tuple[bool, float | None]:
    result = run(
        [
            "ffmpeg",
            "-hide_banner",
            "-nostats",
            "-t",
            f"{seconds + 0.2:.3f}",
            "-i",
            str(media),
            "-af",
            "silencedetect=noise=-48dB:d=0.1",
            "-f",
            "null",
            "-",
        ]
    )
    logs = f"{result.stdout}\n{result.stderr}"
    starts = [float(item) for item in re.findall(r"silence_start:\s*([\d.]+)", logs)]
    ends = [float(item) for item in re.findall(r"silence_end:\s*([\d.]+)", logs)]
    silence_end = ends[0] if starts and starts[0] <= 0.04 and ends else None
    return silence_end is not None and silence_end >= seconds - 0.08, silence_end


def inspect(config: dict[str, Any], media: Path, cover: Path | None = None) -> dict[str, Any]:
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
    cover_seconds = float(config.get("delivery", {}).get("coverIntro", {}).get("durationSeconds", 0))
    minimum_delivery = float(expected["minDurationSeconds"]) + cover_seconds
    maximum_delivery = float(expected["maxDurationSeconds"]) + cover_seconds
    if not minimum_delivery <= duration <= maximum_delivery + (1 / float(expected["fps"])):
        errors.append(
            f"duration {duration:.3f}s is outside "
            f"{minimum_delivery}..{maximum_delivery}s"
        )

    if cover_seconds > 0 and video_streams:
        first_keyframe = first_frame_is_keyframe(media)
        measurements["firstFrameKeyframe"] = first_keyframe
        if not first_keyframe:
            errors.append("frame 0 is not a keyframe")
        silent_ok, silence_end = silent_intro_reaches(media, cover_seconds)
        measurements["silentIntroEndSeconds"] = silence_end
        if not silent_ok:
            errors.append(f"audio is not silent through the {cover_seconds:.2f}s cover intro")
        if cover is None:
            errors.append("approved cover source is required to validate integrated cover frames")
        elif not cover.is_file():
            errors.append(f"cover file not found: {cover}")
        else:
            width = int(video_streams[0].get("width", 0))
            height = int(video_streams[0].get("height", 0))
            sample_times = [0.04, max(0.04, cover_seconds - 0.08)]
            similarities = [
                cover_similarity(media, cover, width, height, seconds)
                for seconds in sample_times
            ]
            measurements["integratedCoverSamples"] = [
                {"seconds": seconds, "similarity": round(similarity, 6)}
                for seconds, similarity in zip(sample_times, similarities)
            ]
            if any(similarity < 0.95 for similarity in similarities):
                errors.append("integrated cover does not match the approved cover")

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
    parser.add_argument("--cover", type=Path)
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
        report = inspect(load_json(args.config), args.media, args.cover)
    except (OSError, ValueError, KeyError, RuntimeError, json.JSONDecodeError) as exc:
        report = {"ok": False, "errors": [str(exc)]}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
