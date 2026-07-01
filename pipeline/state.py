"""Persist pipeline progress to enable resume-after-interruption."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict


class State:
    """Tracks which stages have completed for a project."""

    def __init__(self, path: Path):
        self.path = path
        self.data: Dict[str, str] = {}
        if path.exists():
            try:
                self.data = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                self.data = {}

    def is_done(self, stage: str) -> bool:
        return self.data.get(stage) == "done"

    def mark(self, stage: str, status: str = "done") -> None:
        self.data[stage] = status
        self._save()

    def reset(self) -> None:
        self.data = {}
        self._save()

    def _save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.data, indent=2), encoding="utf-8")
