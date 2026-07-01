"""Step 2: Screenplay generation from the creative brief."""
from __future__ import annotations

from .context import StageContext

SCENE_FIELDS = [
    "scene_number", "location", "time", "characters", "camera_shot",
    "lighting", "dialogue", "narration", "emotion", "action",
    "facial_expression", "camera_movement", "special_effects",
    "sound_effects", "background_music", "transition",
]


def run(ctx: StageContext) -> None:
    brief = ctx.read_json(ctx.paths["stories"] / "creative_brief.json", default={})
    out_path = ctx.paths["stories"] / "screenplay.json"

    duration = int(ctx.config.get("story", "duration_minutes", default=3))
    approx_scenes = max(3, duration * 2)

    ctx.log.info("Step 2: generating screenplay (~%d scenes)", approx_scenes)
    prompt = (
        f"Write a {approx_scenes}-scene screenplay as a JSON array. "
        f"Each scene object must have keys: {', '.join(SCENE_FIELDS)}. "
        f"Base it on this brief:\n{brief}"
    )
    text = ctx.llm.generate(prompt)
    scenes = _parse_scenes(text, approx_scenes, ctx)
    ctx.write_json(out_path, scenes)
    ctx.log.info("Screenplay with %d scenes written to %s", len(scenes), out_path)


def _parse_scenes(text: str, count: int, ctx: StageContext) -> list:
    import json

    if text.strip():
        try:
            start = text.index("[")
            end = text.rindex("]") + 1
            data = json.loads(text[start:end])
            if isinstance(data, list) and data:
                return data
        except (ValueError, json.JSONDecodeError):
            ctx.log.warning("Screenplay output not valid JSON array.")
    ctx.log.warning("Writing placeholder screenplay scaffold.")
    return [
        {f: "" for f in SCENE_FIELDS} | {"scene_number": i + 1}
        for i in range(count)
    ]
