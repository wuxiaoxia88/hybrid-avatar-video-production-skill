#!/usr/bin/env python3
"""Validate a hybrid avatar-video configuration without external side effects."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any


PLACEHOLDER = "configure-me"
FORBIDDEN_KEYS = {
    "apikey",
    "api_key",
    "accesstoken",
    "access_token",
    "oauth_token",
    "authorization",
    "presignedurl",
    "temporarydownloadurl",
}


def load_config(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("configuration root must be a JSON object")
    return data


def nested(config: dict[str, Any], dotted: str) -> Any:
    value: Any = config
    for part in dotted.split("."):
        if not isinstance(value, dict) or part not in value:
            raise KeyError(dotted)
        value = value[part]
    return value


def walk(value: Any, path: str = ""):
    if isinstance(value, dict):
        for key, child in value.items():
            child_path = f"{path}.{key}" if path else key
            yield child_path, key, child
            yield from walk(child, child_path)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk(child, f"{path}[{index}]")


def validate_config(
    config: dict[str, Any], *, allow_placeholders: bool = False
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    required = [
        "workflowVersion",
        "projectRoot",
        "publishMode",
        "batch.dailySlots",
        "batch.maximumPaidSeconds",
        "shotcraft.enabled",
        "shotcraft.adapter",
        "shotcraft.profile",
        "shotcraft.workflowVersion",
        "shotcraft.productionOrder",
        "shotcraft.defaultShotCards",
        "shotcraft.minimumReadHoldSeconds",
        "shotcraft.assetCapture.mode",
        "shotcraft.assetCapture.record",
        "shotcraft.assetCapture.allowLiveDataAtRender",
        "shotcraft.assetCapture.allowSensitiveData",
        "shotcraft.determinism.unseededRandomness",
        "shotcraft.determinism.wallClockAtRender",
        "shotcraft.determinism.browserTimers",
        "shotcraft.determinism.networkFetchAtRender",
        "shotcraft.quality.shotPlanRequired",
        "shotcraft.quality.fullDecodeRequired",
        "shotcraft.quality.contactSheetRequired",
        "shotcraft.quality.representativeFramesRequired",
        "shotcraft.quality.safeAreaReviewRequired",
        "shotcraft.quality.finalManifestRequired",
        "video.width",
        "video.height",
        "video.fps",
        "video.codec",
        "video.audioCodec",
        "video.targetDurationSeconds",
        "video.minDurationSeconds",
        "video.maxDurationSeconds",
        "video.safeArea.left",
        "video.safeArea.right",
        "video.safeArea.top",
        "video.safeArea.bottom",
        "narration.provider",
        "narration.model",
        "narration.voiceId",
        "avatar.providerMode",
        "avatar.engine",
        "avatar.avatarId",
        "avatar.minimumCreditReserve",
        "hybridLayout.shotSystem",
        "hybridLayout.shotPlanRequired",
        "hybridLayout.minimumReadHoldSeconds",
        "hybridLayout.visualSystem",
        "hybridLayout.problemInventoryVisualSystem",
        "asr.maxCerPass",
        "asr.maxCerReview",
        "finalAudio.loudnessMinLufs",
        "finalAudio.loudnessMaxLufs",
        "finalAudio.maxTruePeakDbtp",
        "delivery.userFacingArtifacts",
        "delivery.retainInternalProductionAssets",
        "delivery.coverIntro.mode",
        "delivery.coverIntro.durationSeconds",
        "delivery.coverIntro.contentStartsAtSeconds",
        "delivery.coverIntro.forceKeyframeAtSeconds",
        "delivery.publishingCopy.format",
        "delivery.publishingCopy.fields",
        "delivery.publishingCopy.includePublishingStatus",
        "compliance.automaticPublishing",
    ]
    for dotted in required:
        try:
            nested(config, dotted)
        except KeyError:
            errors.append(f"missing required field: {dotted}")

    if errors:
        return errors, warnings

    for path, key, value in walk(config):
        normalized_key = key.replace("-", "").lower()
        if normalized_key in FORBIDDEN_KEYS and value not in (None, ""):
            errors.append(f"secret-like value must not be stored in config: {path}")
        if isinstance(value, str):
            if PLACEHOLDER in value:
                message = f"placeholder remains: {path}"
                (warnings if allow_placeholders else errors).append(message)
            if re.search(r"/(Users|home)/[^/]+/", value):
                errors.append(f"personal absolute path is not portable: {path}")

    width = nested(config, "video.width")
    height = nested(config, "video.height")
    fps = nested(config, "video.fps")
    minimum = nested(config, "video.minDurationSeconds")
    target = nested(config, "video.targetDurationSeconds")
    maximum = nested(config, "video.maxDurationSeconds")
    if not all(isinstance(item, (int, float)) and item > 0 for item in (width, height, fps)):
        errors.append("video width, height, and fps must be positive numbers")
    if not (0 < minimum <= target <= maximum):
        errors.append("video duration must satisfy 0 < min <= target <= max")

    safe = nested(config, "video.safeArea")
    if any(not isinstance(safe.get(side), (int, float)) or safe[side] < 0 for side in ("left", "right", "top", "bottom")):
        errors.append("safe-area margins must be non-negative numbers")
    elif safe["left"] + safe["right"] >= width or safe["top"] + safe["bottom"] >= height:
        errors.append("safe-area margins leave no usable canvas")

    slots = nested(config, "batch.dailySlots")
    paid_seconds = nested(config, "batch.maximumPaidSeconds")
    if not isinstance(slots, int) or slots < 1:
        errors.append("batch.dailySlots must be a positive integer")
    if not isinstance(paid_seconds, (int, float)) or paid_seconds <= 0:
        errors.append("batch.maximumPaidSeconds must be positive")

    cer_pass = nested(config, "asr.maxCerPass")
    cer_review = nested(config, "asr.maxCerReview")
    if not (0 <= cer_pass < cer_review < 1):
        errors.append("ASR thresholds must satisfy 0 <= pass < review < 1")

    expected_order = [
        "lock_brief_claims_delivery",
        "assign_shot_card_and_hold_beat",
        "freeze_assets_and_layout_manifest",
        "build_visual_timing",
        "add_narration_music_sfx",
        "assemble_captions_and_safe_area",
        "run_project_and_bridge_checks",
        "decode_review_and_manifest",
    ]
    expected_cards = [
        "chart-live-moves",
        "panel-grid-moves",
        "timeline-travel",
        "gauge-readout-moves",
        "integration-hub-map",
    ]
    if nested(config, "shotcraft.enabled") is not True:
        errors.append("shotcraft adapter must be enabled")
    if nested(config, "shotcraft.adapter") != "shotcraft-bridge":
        errors.append("shotcraft.adapter must be shotcraft-bridge")
    if nested(config, "shotcraft.profile") != "fyf-9x16":
        errors.append("shotcraft.profile must be fyf-9x16")
    if nested(config, "shotcraft.workflowVersion") != "shotcraft-fyf-v1":
        errors.append("shotcraft.workflowVersion must be shotcraft-fyf-v1")
    if nested(config, "shotcraft.productionOrder") != expected_order:
        errors.append("shotcraft.productionOrder does not match the fixed staged order")
    if nested(config, "shotcraft.defaultShotCards") != expected_cards:
        errors.append("shotcraft.defaultShotCards does not match the supported card vocabulary")
    shotcraft_hold = nested(config, "shotcraft.minimumReadHoldSeconds")
    if not isinstance(shotcraft_hold, (int, float)) or shotcraft_hold < 0.65:
        errors.append("shotcraft minimumReadHoldSeconds must be at least 0.65")
    if nested(config, "shotcraft.assetCapture.mode") != "frozen-local":
        errors.append("shotcraft asset capture must use frozen-local inputs")
    if nested(config, "shotcraft.assetCapture.record") != [
        "source",
        "capturedAt",
        "sha256",
        "layoutManifest",
        "emptyStatePlateWhenApplicable",
    ]:
        errors.append("shotcraft asset capture record must include source, date, hash, layout, and empty-state evidence")
    if nested(config, "shotcraft.assetCapture.allowLiveDataAtRender") is not False:
        errors.append("live data must not be used at render time")
    if nested(config, "shotcraft.assetCapture.allowSensitiveData") is not False:
        errors.append("sensitive data must not be used in captures")
    for dotted in (
        "shotcraft.determinism.unseededRandomness",
        "shotcraft.determinism.wallClockAtRender",
        "shotcraft.determinism.browserTimers",
        "shotcraft.determinism.networkFetchAtRender",
    ):
        if nested(config, dotted) is not False:
            errors.append(f"{dotted} must remain false")
    for dotted in (
        "shotcraft.quality.shotPlanRequired",
        "shotcraft.quality.fullDecodeRequired",
        "shotcraft.quality.contactSheetRequired",
        "shotcraft.quality.representativeFramesRequired",
        "shotcraft.quality.safeAreaReviewRequired",
        "shotcraft.quality.finalManifestRequired",
    ):
        if nested(config, dotted) is not True:
            errors.append(f"{dotted} must remain true")
    if nested(config, "hybridLayout.shotSystem") != "shotcraft-bridge":
        errors.append("hybridLayout.shotSystem must be shotcraft-bridge")
    if nested(config, "hybridLayout.shotPlanRequired") is not True:
        errors.append("hybridLayout.shotPlanRequired must remain true")
    layout_hold = nested(config, "hybridLayout.minimumReadHoldSeconds")
    if not isinstance(layout_hold, (int, float)) or layout_hold < shotcraft_hold:
        errors.append("hybridLayout minimumReadHoldSeconds must not be below the Shotcraft minimum")
    if not nested(config, "hybridLayout.visualSystem"):
        errors.append("hybridLayout.visualSystem must be explicit")
    if nested(config, "hybridLayout.problemInventoryVisualSystem") != "problem-inventory-dashboard":
        errors.append("hybridLayout.problemInventoryVisualSystem must be problem-inventory-dashboard")

    loud_min = nested(config, "finalAudio.loudnessMinLufs")
    loud_max = nested(config, "finalAudio.loudnessMaxLufs")
    if loud_min > loud_max:
        errors.append("loudnessMinLufs must not exceed loudnessMaxLufs")

    if nested(config, "publishMode") != "package_only":
        warnings.append("publishMode is not package_only; require explicit publishing authorization")
    if nested(config, "compliance.automaticPublishing") is not False:
        errors.append("automaticPublishing must remain false in the reusable Skill config")

    delivery_artifacts = nested(config, "delivery.userFacingArtifacts")
    if delivery_artifacts != ["coverIntegratedVideo", "publishingCopyText"]:
        errors.append("delivery.userFacingArtifacts must contain only the integrated video and publishing copy")
    if nested(config, "delivery.retainInternalProductionAssets") is not True:
        errors.append("internal production assets must be retained for QC and recovery")

    mode = nested(config, "delivery.coverIntro.mode")
    duration = nested(config, "delivery.coverIntro.durationSeconds")
    content_start = nested(config, "delivery.coverIntro.contentStartsAtSeconds")
    keyframe = nested(config, "delivery.coverIntro.forceKeyframeAtSeconds")
    if mode != "prepend_static_silent":
        errors.append("cover intro mode must be prepend_static_silent")
    if not all(isinstance(item, (int, float)) for item in (duration, content_start, keyframe)):
        errors.append("cover intro timings must be numeric")
    elif not (duration == 0.6 and content_start == duration and keyframe == 0):
        errors.append("cover intro must be 0.6 seconds; synchronized content starts after it and frame 0 is a keyframe")

    if nested(config, "delivery.publishingCopy.format") != "plain_text":
        errors.append("publishing copy format must be plain_text")
    if nested(config, "delivery.publishingCopy.fields") != ["title", "body", "tags"]:
        errors.append("publishing copy fields must be exactly title, body, and tags")
    if nested(config, "delivery.publishingCopy.includePublishingStatus") is not False:
        errors.append("publishing copy must not include publishing status")
    if nested(config, "narration.voiceApproved") is not True:
        warnings.append("voice is not marked approved")
    if nested(config, "avatar.avatarApproved") is not True:
        warnings.append("avatar is not marked approved")

    return errors, warnings


def check_tools() -> list[str]:
    return [name for name in ("ffmpeg", "ffprobe") if shutil.which(name) is None]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--allow-placeholders", action="store_true")
    parser.add_argument("--skip-tools", action="store_true")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    try:
        config = load_config(args.config)
        errors, warnings = validate_config(
            config, allow_placeholders=args.allow_placeholders
        )
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        errors, warnings = [f"cannot read configuration: {exc}"], []

    if not args.skip_tools:
        for tool in check_tools():
            errors.append(f"required executable not found: {tool}")

    report = {"ok": not errors, "errors": errors, "warnings": warnings}
    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print("PASS" if report["ok"] else "FAIL")
        for warning in warnings:
            print(f"WARNING: {warning}")
        for error in errors:
            print(f"ERROR: {error}")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
