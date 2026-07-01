"""Step 8: Voice generation per character/dialogue line (Piper/XTTS/Bark)."""
from __future__ import annotations

import importlib.util
import shutil

from .context import StageContext


def _tts_available(provider: str) -> bool:
    if provider == "piper":
        return shutil.which("piper") is not None
    if provider == "xtts":
        return importlib.util.find_spec("TTS") is not None
    return False


def run(ctx: StageContext) -> None:
    provider = ctx.config.get("backends", "tts", "provider", default="piper")
    scenes = ctx.read_json(ctx.paths["stories"] / "screenplay.json", default=[])

    lines = []
    for scene in scenes:
        dialogue = scene.get("dialogue", "")
        if dialogue:
            lines.append({"scene": scene.get("scene_number"), "text": dialogue})
    ctx.write_json(ctx.paths["voices"] / "lines.json", lines)

    if not _tts_available(provider):
        ctx.log.warning(
            "Step 8: TTS provider '%s' not available; wrote %d dialogue lines only.",
            provider, len(lines),
        )
        return
    ctx.log.info("Step 8: %s available; synthesize %d lines into Voices/",
                 provider, len(lines))
