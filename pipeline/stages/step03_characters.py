"""Step 3: Character identity preparation and real-face ingestion."""
from __future__ import annotations

import importlib.util

from .context import StageContext


def _have(module: str) -> bool:
    return importlib.util.find_spec(module) is not None


def run(ctx: StageContext) -> None:
    chars = ctx.config.get("story", "characters", default=[])
    profiles = []
    have_face = _have("insightface")

    for ch in chars:
        name = ch.get("name") if isinstance(ch, dict) else str(ch)
        cdir = ctx.paths["characters"] / name
        (cdir / "input").mkdir(parents=True, exist_ok=True)
        (cdir / "processed").mkdir(parents=True, exist_ok=True)
        refs = sorted((cdir / "input").glob("*.*"))
        profiles.append(
            {
                "name": name,
                "description": ch.get("description", "") if isinstance(ch, dict) else "",
                "reference_images": [str(p) for p in refs],
                "identity_locked": bool(refs) and have_face,
            }
        )
        if refs and not have_face:
            ctx.log.warning(
                "InsightFace not installed; skipping face processing for %s.",
                name,
            )
        elif not refs:
            ctx.log.info("No reference images for %s in %s/input", name, cdir)

    ctx.write_json(ctx.paths["characters"] / "profiles.json", profiles)
    ctx.log.info("Step 3: prepared %d character profile(s)", len(profiles))
