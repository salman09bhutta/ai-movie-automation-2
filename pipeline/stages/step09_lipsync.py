"""Step 9: Lip sync (SadTalker/MuseTalk) driving faces from audio."""
from __future__ import annotations

from .context import StageContext


def run(ctx: StageContext) -> None:
    ctx.log.warning(
        "Step 9: lip-sync backend (SadTalker/MuseTalk) not configured; skipping. "
        "Install one and point this stage at Voices/ + Images/."
    )
