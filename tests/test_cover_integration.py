from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


INTEGRATE = load_module("integrate_cover", ROOT / "scripts" / "integrate_cover.py")
MEDIA_QC = load_module("media_qc", ROOT / "scripts" / "media_qc.py")


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg and ffprobe required")
class CoverIntegrationTests(unittest.TestCase):
    def test_static_silent_cover_is_prepended_without_content_desync(self):
        with tempfile.TemporaryDirectory(prefix="cover-integration-") as directory:
            root = Path(directory)
            cover = root / "cover.png"
            source = root / "content.mp4"
            final = root / "final.mp4"
            subprocess.run(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-y",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=red:s=180x320",
                    "-frames:v",
                    "1",
                    "-threads",
                    "1",
                    str(cover),
                ],
                check=True,
            )
            subprocess.run(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-y",
                    "-f",
                    "lavfi",
                    "-i",
                    "color=c=blue:s=180x320:r=25:d=1",
                    "-f",
                    "lavfi",
                    "-i",
                    "sine=frequency=880:sample_rate=48000:duration=1",
                    "-c:v",
                    "libx264",
                    "-preset",
                    "ultrafast",
                    "-pix_fmt",
                    "yuv420p",
                    "-c:a",
                    "aac",
                    "-ac",
                    "1",
                    "-shortest",
                    str(source),
                ],
                check=True,
            )

            report = INTEGRATE.integrate_cover(cover, source, final, 0.6)
            self.assertTrue(report["ok"])
            self.assertAlmostEqual(report["deliveryDurationSeconds"], 1.6, delta=0.1)
            self.assertTrue(MEDIA_QC.first_frame_is_keyframe(final))
            silent_ok, silence_end = MEDIA_QC.silent_intro_reaches(final, 0.6)
            self.assertTrue(silent_ok)
            self.assertGreaterEqual(silence_end, 0.52)
            self.assertGreater(MEDIA_QC.cover_similarity(final, cover, 180, 320, 0.04), 0.95)
            self.assertGreater(MEDIA_QC.cover_similarity(final, cover, 180, 320, 0.52), 0.95)
            self.assertLess(MEDIA_QC.cover_similarity(final, cover, 180, 320, 0.72), 0.8)
            with (ROOT / "assets" / "pipeline.example.json").open(encoding="utf-8") as handle:
                config = json.load(handle)
            config["video"].update(
                {
                    "width": 180,
                    "height": 320,
                    "targetDurationSeconds": 1,
                    "minDurationSeconds": 1,
                    "maxDurationSeconds": 1,
                }
            )
            config["finalAudio"].update(
                {
                    "loudnessMinLufs": -40,
                    "loudnessMaxLufs": 0,
                    "maxTruePeakDbtp": 0,
                }
            )
            qc = MEDIA_QC.inspect(config, final, cover)
            self.assertTrue(qc["ok"], qc["errors"])
            self.assertEqual(qc["measurements"]["firstFrameKeyframe"], True)
            self.assertEqual(len(qc["measurements"]["integratedCoverSamples"]), 2)


if __name__ == "__main__":
    unittest.main()
