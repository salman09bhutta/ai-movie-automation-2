"""Step 12: Image-to-video clip generation per shot.

When no video model is wired, this produces still-frame clips with FFmpeg so the
rest of the pipeline (edit/export) remains testable end-to-end.
"""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from .context import StageContext


def run(ctx: StageContext) -> None:
    if shutil.which("ffmpeg") is None:
        ctx.log.warning("Step 12: FFmpeg not found; cannot build clips. Skipping.")
        return

    manifest = ctx.read_json(ctx.paths["images"] / "manifest.json", default=[])
    seconds = int(ctx.config.get("video", "clip_seconds", default=4))
    fps = int(ctx.config.get("video", "fps", default=24))
    w, h = ctx.config.resolution
    made = 0

    for item in manifest:
        img = Path(item["output"])
        clip = ctx.paths["videos"] / (img.stem + ".mp4")
        if not img.exists():
            _placeholder_clip(clip, seconds, fps, w, h)
        else:
            _still_to_clip(img, clip, seconds, fps, w, h)
        made += 1

    ctx.log.info("Step 12: produced %d clip(s) in %s", made, ctx.paths["videos"])


def _still_to_clip(img: Path, out: Path, sec: int, fps: int, w: int, h: int) -> None:
    subprocess.run(
        [
            "ffmpeg", "-y", "-loop", "1", "-i", str(img), "-t", str(sec),
            "-vf", f"scale={w}:{h}:force_original_aspect_ratio=cover,crop={w}:{h}",
            "-r", str(fps), "-pix_fmt", "yuv420p", str(out),
        ],
        check=False, capture_output=True,
    )


def _placeholder_clip(out: Path, sec: int, fps: int, w: int, h: int) -> None:
    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "lavfi",
            "-i", f"color=c=black:s={w}x{h}:d={sec}:r={fps}",
            "-pix_fmt", "yuv420p", str(out),
        ],
        check=False, capture_output=True,
    )
