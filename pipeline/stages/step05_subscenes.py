"""Step 5: Split each scene into cinematic sub-shots with motion metadata."""
from __future__ import annotations

from .context import StageContext

MOTION_KEYS = [
    "camera_movement", "character_movement", "environment_animation",
    "object_animation", "particles", "weather", "lighting", "motion_details",
]


def run(ctx: StageContext) -> None:
    scenes = ctx.read_json(ctx.paths["stories"] / "screenplay.json", default=[])
    shots_per_scene = 5
    all_shots = []

    for scene in scenes:
        n = scene.get("scene_number", len(all_shots) + 1)
        for s in range(1, shots_per_scene + 1):
            shot_id = f"{int(n)}.{s}"
            all_shots.append(
                {
                    "shot_id": shot_id,
                    "scene": n,
                    "index": s,
                    "source_action": scene.get("action", ""),
                    **{k: scene.get(k, "") for k in MOTION_KEYS},
                }
            )

    ctx.write_json(ctx.paths["subscenes"] / "shots.json", all_shots)
    ctx.log.info("Step 5: expanded %d scenes into %d shots",
                 len(scenes), len(all_shots))
