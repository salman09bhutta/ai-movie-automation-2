"""Step 13: Video enhancement (Real-ESRGAN, RIFE, GFPGAN, color grade)."""
from __future__ import annotations

import importlib.util

from .context import StageContext


def run(ctx: StageContext) -> None:
    have_upscaler = importlib.util.find_spec("realesrgan") is not None
    if not have_upscaler:
        ctx.log.warning(
            "Step 13: enhancement backends not installed; passing clips through "
            "unmodified."
        )
        return
    ctx.log.info("Step 13: enhancement backends available; process Videos/ here.")
