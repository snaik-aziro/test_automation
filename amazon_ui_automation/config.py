"""Centralized configuration for the Amazon UI automation suite."""
from __future__ import annotations

from dataclasses import dataclass
import os


def _as_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    """Runtime settings customizable through environment variables."""

    base_url: str = os.getenv("BASE_URL", "https://www.amazon.in/")
    sign_in_path: str = os.getenv("SIGN_IN_PATH", "/ap/signin")
    default_timeout: int = int(os.getenv("PLAYWRIGHT_TIMEOUT", "10000"))
    slow_mo: int = int(os.getenv("PLAYWRIGHT_SLOWMO", "75"))
    headless: bool = _as_bool(os.getenv("HEADLESS", "false"))


settings = Settings()
