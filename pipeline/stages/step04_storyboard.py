"""Step 4: Storyboard image generation via ComfyUI (SDXL/Flux)."""
from __future__ import annotations

import requests

from .context import StageContext


def run(ctx: StageContext) -> None:
    scenes = ctx.read_json(ctx.paths["stories"] / "screenplay.json", default=[])
    brief = ctx.read_json(ctx.paths["stories"] / "creative_brief.json", default={})
    endpoint = ctx.config.get("backends", "comfyui", "endpoint",
                              default="http://127.0.0.1:8188")

    manifest = []
    for scene in scenes:
        n = scene.get("scene_number", len(manifest) + 1)
        prompt = _scene_prompt(scene, brief)
        out_file = ctx.paths["storyboard"] / f"Scene_{int(n):03d}.png"
        manifest.append({"scene": n, "prompt": prompt, "output": str(out_file)})

    ctx.write_json(ctx.paths["storyboard"] / "prompts.json", manifest)

    if _comfy_up(endpoint):
        ctx.log.info("Step 4: ComfyUI reachable; submit jobs from prompts.json")
        ctx.log.warning(
            "ComfyUI workflow template not yet configured; wrote prompts only."
        )
    else:
        ctx.log.warning(
            "ComfyUI not reachable at %s; wrote %d scene prompts only.",
            endpoint, len(manifest),
        )


def _scene_prompt(scene: dict, brief: dict) -> str:
    parts = [
        scene.get("action", ""),
        f"location: {scene.get('location', '')}",
        f"lighting: {scene.get('lighting', '')}",
        f"shot: {scene.get('camera_shot', '')}",
        f"mood: {scene.get('emotion', '')}",
        f"style: {brief.get('cinematic_style', 'cinematic, photorealistic')}",
        f"palette: {brief.get('color_palette', '')}",
        "ultra realistic, highly detailed, film still",
    ]
    return ", ".join(p for p in parts if p and not p.endswith(": "))


def _comfy_up(endpoint: str) -> bool:
    try:
        return requests.get(f"{endpoint.rstrip('/')}/system_stats", timeout=5).ok
    except requests.RequestException:
        return False
