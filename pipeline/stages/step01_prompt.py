"""Step 1: Prompt engineering. Expands user inputs into a rich creative brief."""
from __future__ import annotations

from .context import StageContext

SYSTEM = (
    "You are a film director and prompt engineer. Expand the brief into a "
    "detailed, coherent creative bible. Respond in strict JSON."
)

FIELDS = [
    "story_outline",
    "character_descriptions",
    "character_relations",
    "environment_description",
    "camera_style",
    "cinematic_style",
    "color_palette",
    "mood",
    "dialogue_style",
]


def run(ctx: StageContext) -> None:
    story = ctx.config.get("story", default={})
    out_path = ctx.paths["stories"] / "creative_brief.json"

    prompt = (
        "Given this movie brief, produce a JSON object with keys: "
        + ", ".join(FIELDS)
        + ".\nBrief:\n"
        + _format_brief(story)
    )
    ctx.log.info("Step 1: generating creative brief")
    text = ctx.llm.generate(prompt, system=SYSTEM)

    brief = _parse_or_placeholder(text, story, ctx)
    ctx.write_json(out_path, brief)
    ctx.log.info("Creative brief written to %s", out_path)


def _format_brief(story: dict) -> str:
    lines = []
    for key, value in story.items():
        lines.append(f"- {key}: {value}")
    return "\n".join(lines)


def _parse_or_placeholder(text: str, story: dict, ctx: StageContext) -> dict:
    import json

    if text.strip():
        try:
            start = text.index("{")
            end = text.rindex("}") + 1
            return json.loads(text[start:end])
        except (ValueError, json.JSONDecodeError):
            ctx.log.warning("LLM output not valid JSON; storing raw text.")
            return {"raw": text}
    ctx.log.warning("No LLM output; writing placeholder brief from raw inputs.")
    return {field: story.get(field, "") for field in FIELDS} | {"source": "placeholder"}
