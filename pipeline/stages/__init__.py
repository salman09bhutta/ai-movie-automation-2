"""Pipeline stages.

Each stage exposes a ``run(ctx)`` function taking a StageContext and returning
nothing. Stages must be idempotent and skip gracefully when their required
external tool is not installed.
"""
from . import (
    step01_prompt,
    step02_screenplay,
    step03_characters,
    step04_storyboard,
    step05_subscenes,
    step06_images,
    step07_face_sync,
    step08_voice,
    step09_lipsync,
    step10_gestures,
    step11_background,
    step12_clips,
    step13_enhance,
    step14_edit,
    step15_export,
)

# Ordered stage registry: (state_key, module).
REGISTRY = [
    ("prompt_engineering", step01_prompt),
    ("screenplay", step02_screenplay),
    ("characters", step03_characters),
    ("storyboard", step04_storyboard),
    ("subscenes", step05_subscenes),
    ("image_generation", step06_images),
    ("face_sync", step07_face_sync),
    ("voice", step08_voice),
    ("lip_sync", step09_lipsync),
    ("gestures", step10_gestures),
    ("background_animation", step11_background),
    ("clip_generation", step12_clips),
    ("enhancement", step13_enhance),
    ("editing", step14_edit),
    ("export", step15_export),
]
