"""Configuration loading and validation."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict

try:
    import yaml
except ImportError as exc:  # pragma: no cover
    raise SystemExit(
        "PyYAML is required. Install with: pip install -r requirements.txt"
    ) from exc


RESOLUTIONS = {
    "480p": (854, 480),
    "720p": (1280, 720),
    "1080p": (1920, 1080),
    "1440p": (2560, 1440),
    "2k": (2560, 1440),
    "4k": (3840, 2160),
}


@dataclass
class Config:
    raw: Dict[str, Any] = field(default_factory=dict)
    path: Path = Path("config.yaml")

    @classmethod
    def load(cls, path: str | Path) -> "Config":
        p = Path(path)
        if not p.exists():
            raise FileNotFoundError(f"Config file not found: {p}")
        data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        cfg = cls(raw=data, path=p)
        cfg.validate()
        return cfg

    # Convenience accessors -------------------------------------------------
    def get(self, *keys: str, default: Any = None) -> Any:
        node: Any = self.raw
        for key in keys:
            if not isinstance(node, dict) or key not in node:
                return default
            node = node[key]
        return node

    @property
    def project_name(self) -> str:
        return self.get("project", "name", default="UntitledMovie")

    @property
    def output_root(self) -> Path:
        return Path(self.get("project", "output_root", default="Projects"))

    @property
    def project_dir(self) -> Path:
        return self.output_root / self.project_name

    @property
    def resolution(self) -> tuple[int, int]:
        name = str(self.get("video", "resolution", default="1080p")).lower()
        return RESOLUTIONS.get(name, RESOLUTIONS["1080p"])

    def stage_enabled(self, name: str) -> bool:
        return bool(self.get("pipeline", "stages", name, default=True))

    @property
    def resume(self) -> bool:
        return bool(self.get("pipeline", "resume", default=True))

    # Validation ------------------------------------------------------------
    def validate(self) -> None:
        res = str(self.get("video", "resolution", default="1080p")).lower()
        if res not in RESOLUTIONS:
            raise ValueError(
                f"Invalid resolution '{res}'. Choose one of: {sorted(RESOLUTIONS)}"
            )
        clip = int(self.get("video", "clip_seconds", default=4))
        if not 1 <= clip <= 6:
            raise ValueError("video.clip_seconds must be between 1 and 6")
        fmt = str(self.get("video", "export_format", default="mp4")).lower()
        if fmt not in {"mp4", "mov", "mkv", "avi"}:
            raise ValueError("video.export_format must be mp4|mov|mkv|avi")
