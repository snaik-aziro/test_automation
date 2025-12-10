"""Centralized configuration for the Amazon UI automation framework."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_ENV_PATH = _PROJECT_ROOT / ".env"

if _ENV_PATH.exists():
    load_dotenv(_ENV_PATH)
else:
    # Fall back to the default .env discovery to support environment variables
    load_dotenv()


def _to_bool(value: str | None, *, default: bool) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y"}


@dataclass(frozen=True)
class Settings:
    """Strongly typed view over environment driven configuration."""

    base_url: str = os.getenv("BASE_URL", "https://www.amazon.in/")
    login_url: str = os.getenv("LOGIN_URL", "https://www.amazon.in/ap/signin")
    username: str = os.getenv("AMZ_USERNAME", "invalid_user@example.com")
    password: str = os.getenv("AMZ_PASSWORD", "InvalidPassword123!")
    browser_name: str = os.getenv("BROWSER", "chromium")
    headless: bool = _to_bool(os.getenv("HEADLESS"), default=True)
    slow_mo: int = int(os.getenv("PLAYWRIGHT_SLOWMO_MS", "0"))
    default_timeout: int = int(os.getenv("DEFAULT_TIMEOUT_MS", "10000"))
    locale: str = os.getenv("BROWSER_LOCALE", "en-IN")
    viewport_width: int = int(os.getenv("VIEWPORT_WIDTH", "1366"))
    viewport_height: int = int(os.getenv("VIEWPORT_HEIGHT", "768"))


settings = Settings()
