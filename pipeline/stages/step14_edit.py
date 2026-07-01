"""Step 14: Concatenate clips into a single timeline with FFmpeg."""
from __future__ import annotations

import shutil
import subprocess

from .context import StageContext


def run(ctx: StageContext) -> None:
    if shutil.which("ffmpeg") is None:
        ctx.log.warning("Step 14: FFmpeg not found; cannot edit. Skipping.")
        return

    clips = sorted(ctx.paths["videos"].glob("*.mp4"))
    if not clips:
        ctx.log.warning("Step 14: no clips found in %s; nothing to edit.",
                        ctx.paths["videos"])
        return

    concat_file = ctx.paths["cache"] / "concat.txt"
    concat_file.write_text(
        "".join(f"file '{c.resolve().as_posix()}'\n" for c in clips),
        encoding="utf-8",
    )
    timeline = ctx.paths["cache"] / "timeline.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0",
            "-i", str(concat_file), "-c", "copy", str(timeline),
        ],
        check=False, capture_output=True,
    )
    ctx.log.info("Step 14: assembled timeline from %d clip(s)", len(clips))
