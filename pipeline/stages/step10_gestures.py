"""Step 10: Body gesture / pose animation (AnimateDiff + ControlNet)."""
from __future__ import annotations

from .context import StageContext


def run(ctx: StageContext) -> None:
    ctx.log.warning(
        "Step 10: gesture animation backend not configured; skipping. "
        "Wire AnimateDiff/LivePortrait here."
    )
