"""Create the standard project directory structure."""
from __future__ import annotations

from pathlib import Path
from typing import Dict

SUBDIRS = [
    "Stories",
    "Characters",
    "Storyboard",
    "Images",
    "SubScenes",
    "Voices",
    "Audio",
    "Music",
    "SFX",
    "Videos",
    "Exports",
    "Cache",
]

# Shared across projects.
SHARED = ["Models", "Logs"]


def build_workspace(project_dir: Path) -> Dict[str, Path]:
    """Create all folders and return a name -> Path map."""
    paths: Dict[str, Path] = {"project": project_dir}
    project_dir.mkdir(parents=True, exist_ok=True)
    for name in SUBDIRS:
        p = project_dir / name
        p.mkdir(parents=True, exist_ok=True)
        paths[name.lower()] = p
    for name in SHARED:
        p = Path(name)
        p.mkdir(parents=True, exist_ok=True)
        paths[name.lower()] = p
    return paths
