"""Step 7: Apply consistent character identity to generated frames."""
from __future__ import annotations

import importlib.util

from .context import StageContext


def run(ctx: StageContext) -> None:
    if importlib.util.find_spec("insightface") is None:
        ctx.log.warning(
            "Step 7: InsightFace not installed; skipping face synchronization."
        )
        return
    profiles = ctx.read_json(ctx.paths["characters"] / "profiles.json", default=[])
    locked = [p for p in profiles if p.get("identity_locked")]
    ctx.log.info(
        "Step 7: %d locked identities available for face swap. "
        "Wire ReActor swap over Images/ here.", len(locked)
    )
