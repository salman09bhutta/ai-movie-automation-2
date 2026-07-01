"""Thin client for a local LLM (Ollama) with a safe offline fallback."""
from __future__ import annotations

import json
import logging
from typing import Optional

import requests

log = logging.getLogger("movie")


class LocalLLM:
    def __init__(self, endpoint: str, model: str, provider: str = "ollama"):
        self.endpoint = endpoint.rstrip("/")
        self.model = model
        self.provider = provider

    def available(self) -> bool:
        if self.provider != "ollama":
            return False
        try:
            r = requests.get(f"{self.endpoint}/api/tags", timeout=5)
            return r.ok
        except requests.RequestException:
            return False

    def generate(self, prompt: str, system: Optional[str] = None) -> str:
        """Generate text. Returns '' if no local LLM is reachable."""
        if not self.available():
            log.warning(
                "Local LLM unavailable (%s @ %s). Returning empty result. "
                "Start Ollama and pull the model to enable generation.",
                self.model,
                self.endpoint,
            )
            return ""
        payload = {"model": self.model, "prompt": prompt, "stream": False}
        if system:
            payload["system"] = system
        try:
            r = requests.post(
                f"{self.endpoint}/api/generate", json=payload, timeout=600
            )
            r.raise_for_status()
            return r.json().get("response", "")
        except (requests.RequestException, json.JSONDecodeError) as exc:
            log.error("LLM generation failed: %s", exc)
            return ""
