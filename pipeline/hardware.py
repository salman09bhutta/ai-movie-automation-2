"""GPU detection and memory monitoring with graceful CPU fallback."""
from __future__ import annotations

import logging
import shutil
import subprocess
from typing import Optional

log = logging.getLogger("movie")


def detect_device(preference: str = "auto") -> str:
    """Return 'cuda' or 'cpu'. Respects an explicit preference."""
    if preference in ("cuda", "cpu"):
        return preference
    try:
        import torch  # type: ignore

        if torch.cuda.is_available():
            return "cuda"
    except Exception:
        pass
    # Fall back to nvidia-smi presence check when torch is not installed.
    if shutil.which("nvidia-smi"):
        return "cuda"
    return "cpu"


def gpu_free_memory_mb() -> Optional[int]:
    """Return free GPU memory in MB, or None if unavailable."""
    if not shutil.which("nvidia-smi"):
        return None
    try:
        out = subprocess.check_output(
            [
                "nvidia-smi",
                "--query-gpu=memory.free",
                "--format=csv,noheader,nounits",
            ],
            text=True,
            timeout=10,
        )
        return int(out.strip().splitlines()[0])
    except Exception as exc:  # pragma: no cover
        log.debug("Could not query GPU memory: %s", exc)
        return None


def warn_if_low_memory(threshold_mb: int) -> None:
    free = gpu_free_memory_mb()
    if free is not None and free < threshold_mb:
        log.warning(
            "Low GPU memory: %d MB free (threshold %d MB). "
            "Consider lowering resolution or clip length.",
            free,
            threshold_mb,
        )
