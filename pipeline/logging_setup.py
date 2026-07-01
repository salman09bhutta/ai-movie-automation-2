"""Central logging configuration writing to console and a log file."""
from __future__ import annotations

import logging
from pathlib import Path

try:
    from rich.logging import RichHandler
    _HAVE_RICH = True
except ImportError:  # pragma: no cover
    _HAVE_RICH = False


def setup_logging(log_dir: Path, level: int = logging.INFO) -> logging.Logger:
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "pipeline.log"

    logger = logging.getLogger("movie")
    logger.setLevel(level)
    logger.handlers.clear()

    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)-7s %(name)s: %(message)s")
    )
    logger.addHandler(file_handler)

    if _HAVE_RICH:
        console_handler: logging.Handler = RichHandler(
            rich_tracebacks=True, show_path=False
        )
    else:
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(logging.Formatter("%(levelname)-7s %(message)s"))
    logger.addHandler(console_handler)

    logger.debug("Logging initialised. File: %s", log_file)
    return logger
