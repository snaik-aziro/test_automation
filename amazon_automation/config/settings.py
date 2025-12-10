import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parents[2]
load_dotenv(ROOT_DIR / ".env")


def _bool_from_env(value: Optional[str], *, default: bool) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    """Centralized configuration for the Playwright test framework."""

    base_url: str = os.getenv("AMAZON_BASE_URL", "https://www.amazon.in/")
    headless: bool = _bool_from_env(os.getenv("HEADLESS"), default=True)
    slow_mo_ms: int = int(os.getenv("PLAYWRIGHT_SLOW_MO", "0"))
    default_timeout: int = int(os.getenv("PLAYWRIGHT_TIMEOUT", "60000"))
    viewport_width: int = int(os.getenv("VIEWPORT_WIDTH", "1280"))
    viewport_height: int = int(os.getenv("VIEWPORT_HEIGHT", "720"))
    valid_username: str = os.getenv("AMAZON_USERNAME", "")
    valid_password: str = os.getenv("AMAZON_PASSWORD", "")
    invalid_username: str = os.getenv("AMAZON_INVALID_USERNAME", "invalid_user@example.com")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()

