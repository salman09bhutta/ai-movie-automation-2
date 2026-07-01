"""Step 11: Background/environment animation (AnimateDiff, particle passes)."""
from __future__ import annotations

from .context import StageContext


def run(ctx: StageContext) -> None:
    ctx.log.warning(
        "Step 11: background animation backend not configured; skipping."
    )
