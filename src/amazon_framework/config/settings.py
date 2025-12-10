"""Centralized settings and environment management."""

from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Optional

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - dependency is ensured in pyproject
    load_dotenv = None  # type: ignore


def _str_to_bool(value: Optional[str], default: bool) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


PROJECT_ROOT = Path(__file__).resolve().parents[3]
ENV_PATH = PROJECT_ROOT / ".env"

if load_dotenv:
    load_dotenv(ENV_PATH)


@dataclass(frozen=True)
class Settings:
    base_url: str = "https://www.amazon.in/"
    browser: str = "chromium"
    headless: bool = True
    slow_mo_ms: int = 0
    default_timeout: int = 5_000
    username: Optional[str] = None
    password: Optional[str] = None

    @property
    def project_root(self) -> Path:
        return PROJECT_ROOT

    @property
    def data_dir(self) -> Path:
        return PROJECT_ROOT / "data"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Singleton-like accessor for framework settings."""

    return Settings(
        base_url=os.getenv("BASE_URL", Settings.base_url),
        browser=os.getenv("BROWSER", Settings.browser),
        headless=_str_to_bool(os.getenv("HEADLESS"), Settings.headless),
        slow_mo_ms=int(os.getenv("SLOW_MO_MS", Settings.slow_mo_ms)),
        default_timeout=int(os.getenv("PLAYWRIGHT_TIMEOUT", Settings.default_timeout)),
        username=os.getenv("AMAZON_USERNAME"),
        password=os.getenv("AMAZON_PASSWORD"),
    )
