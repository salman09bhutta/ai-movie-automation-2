"""Shared context object passed to every stage."""
from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Dict

from pipeline.config import Config
from pipeline.llm import LocalLLM


@dataclass
class StageContext:
    config: Config
    paths: Dict[str, Path]
    device: str
    log: logging.Logger
    llm: LocalLLM

    def read_json(self, path: Path, default=None):
        import json

        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
        return default

    def write_json(self, path: Path, data) -> None:
        import json

        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
