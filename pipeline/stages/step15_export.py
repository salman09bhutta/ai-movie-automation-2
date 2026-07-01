"""Step 15: Final export to the chosen container, resolution, and bitrate."""
from __future__ import annotations

import shutil
import subprocess

from .context import StageContext


def run(ctx: StageContext) -> None:
    if shutil.which("ffmpeg") is None:
        ctx.log.warning("Step 15: FFmpeg not found; cannot export. Skipping.")
        return

    timeline = ctx.paths["cache"] / "timeline.mp4"
    if not timeline.exists():
        ctx.log.warning("Step 15: no timeline.mp4 to export.")
        return

    fmt = str(ctx.config.get("video", "export_format", default="mp4")).lower()
    bitrate = str(ctx.config.get("video", "bitrate", default="12M"))
    w, h = ctx.config.resolution
    out = ctx.paths["exports"] / f"{ctx.config.project_name}.{fmt}"

    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(timeline),
            "-vf", f"scale={w}:{h}",
            "-b:v", bitrate, "-c:v", "libx264", "-preset", "medium",
            "-pix_fmt", "yuv420p", str(out),
        ],
        check=False, capture_output=True,
    )
    ctx.log.info("Step 15: exported final movie to %s", out)
