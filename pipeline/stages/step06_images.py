"""Step 6: Per-shot key-frame image generation (ComfyUI/SDXL/Flux)."""
from __future__ import annotations

from .context import StageContext


def run(ctx: StageContext) -> None:
    shots = ctx.read_json(ctx.paths["subscenes"] / "shots.json", default=[])
    manifest = []
    for shot in shots:
        out = ctx.paths["images"] / f"Shot_{shot['shot_id'].replace('.', '_')}.png"
        manifest.append({"shot_id": shot["shot_id"], "output": str(out)})
    ctx.write_json(ctx.paths["images"] / "manifest.json", manifest)
    ctx.log.warning(
        "Step 6: image backend not configured; wrote manifest for %d shots. "
        "Connect ComfyUI + a workflow template to generate images.",
        len(manifest),
    )
