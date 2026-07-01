"""Pipeline orchestrator: runs stages in order with resume and progress."""
from __future__ import annotations

import argparse
import sys

from pipeline.config import Config
from pipeline.hardware import detect_device, warn_if_low_memory
from pipeline.llm import LocalLLM
from pipeline.logging_setup import setup_logging
from pipeline.stages import REGISTRY
from pipeline.stages.context import StageContext
from pipeline.state import State
from pipeline.workspace import build_workspace

try:
    from tqdm import tqdm
except ImportError:  # pragma: no cover
    tqdm = None  # type: ignore


def parse_args(argv=None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="AI Movie Automation pipeline")
    p.add_argument("--config", default="config.yaml", help="Path to config file")
    p.add_argument("--reset", action="store_true", help="Clear resume state")
    p.add_argument("--only", help="Run only this stage key")
    return p.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    config = Config.load(args.config)

    paths = build_workspace(config.project_dir)
    log = setup_logging(paths["logs"])
    log.info("Project: %s", config.project_name)

    device = detect_device(config.get("hardware", "device", default="auto"))
    log.info("Compute device: %s", device)
    if device == "cuda":
        warn_if_low_memory(int(config.get("hardware", "gpu_memory_warn_mb",
                                          default=1024)))

    llm = LocalLLM(
        endpoint=config.get("backends", "llm", "endpoint",
                            default="http://127.0.0.1:11434"),
        model=config.get("backends", "llm", "model", default="llama3"),
        provider=config.get("backends", "llm", "provider", default="ollama"),
    )

    state = State(paths["project"] / "state.json")
    if args.reset:
        state.reset()
        log.info("Resume state cleared.")

    ctx = StageContext(config=config, paths=paths, device=device, log=log, llm=llm)

    stages = REGISTRY
    if args.only:
        stages = [(k, m) for k, m in REGISTRY if k == args.only]
        if not stages:
            log.error("Unknown stage key: %s", args.only)
            return 2

    iterator = stages
    if tqdm is not None:
        iterator = tqdm(stages, desc="Pipeline", unit="stage")

    failures = 0
    for key, module in iterator:
        if not config.stage_enabled(key):
            log.info("Skipping disabled stage: %s", key)
            continue
        if config.resume and not args.only and state.is_done(key):
            log.info("Resume: stage already done: %s", key)
            continue
        log.info("=== Stage: %s ===", key)
        try:
            module.run(ctx)
            state.mark(key, "done")
        except Exception as exc:  # noqa: BLE001
            failures += 1
            state.mark(key, "failed")
            log.exception("Stage '%s' failed: %s", key, exc)

    if failures:
        log.error("Pipeline completed with %d failed stage(s).", failures)
        return 1
    log.info("Pipeline completed successfully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
