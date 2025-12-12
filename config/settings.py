"""Runtime configuration for the Playwright Amazon framework."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv


def _as_bool(value: str | None, default: bool = False) -> bool:
    """Convert common truthy/falsey strings into bools."""
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _as_int(value: str | None, default: int) -> int:
    """Convert a string to int with fallback."""
    try:
        return int(value) if value is not None else default
    except ValueError:
        return default


@dataclass(frozen=True)
class BrowserConfig:
    """Parameters for launching a browser instance."""

    name: Literal["chromium", "firefox", "webkit"]
    headless: bool
    slow_mo: float


@dataclass(frozen=True)
class Settings:
    """Top-level configuration exposed to the tests."""

    base_url: str
    login_path: str
    username: str
    password: str
    locale: str
    default_timeout: int
    viewport_width: int
    viewport_height: int
    browser: BrowserConfig

    @property
    def login_url(self) -> str:
        """Full URL of the Amazon login page."""
        return f"{self.base_url.rstrip('/')}{self.login_path}"


def _load_env_file() -> None:
    """Load .env if present at project root."""
    env_path = Path(__file__).resolve().parent.parent / ".env"
    if env_path.exists():
        load_dotenv(env_path)
    else:
        load_dotenv()  # fall back to default behavior


def _build_settings() -> Settings:
    browser_name = os.getenv("BROWSER", "chromium").lower()
    if browser_name not in {"chromium", "firefox", "webkit"}:
        raise ValueError(
            f"Unsupported browser '{browser_name}'. "
            "Choose from chromium | firefox | webkit."
        )

    return Settings(
        base_url=os.getenv("BASE_URL", "https://www.amazon.in"),
        login_path=os.getenv("LOGIN_PATH", "/ap/signin"),
        username=os.getenv("AMAZON_USERNAME", "").strip(),
        password=os.getenv("AMAZON_PASSWORD", "").strip(),
        locale=os.getenv("LOCALE", "en-IN"),
        default_timeout=_as_int(os.getenv("DEFAULT_TIMEOUT_MS"), 30000),
        viewport_width=_as_int(os.getenv("VIEWPORT_WIDTH"), 1280),
        viewport_height=_as_int(os.getenv("VIEWPORT_HEIGHT"), 720),
        browser=BrowserConfig(
            name=browser_name,  # type: ignore[arg-type]
            headless=_as_bool(os.getenv("HEADLESS"), default=True),
            slow_mo=float(os.getenv("SLOW_MO_MS", "0")),
        ),
    )


_load_env_file()
settings = _build_settings()
