"""Centralized configuration for the Amazon login automation suite."""
from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = PROJECT_ROOT / ".env"

# Load environment variables when module is imported
load_dotenv(ENV_PATH)

BrowserName = Literal["chromium", "firefox", "webkit"]


@dataclass(frozen=True)
class Config:
    """Stores framework-wide configuration values."""

    base_url: str = os.getenv("BASE_URL", "https://www.amazon.in/")
    browser_name: BrowserName = os.getenv("BROWSER", "chromium")  # type: ignore[assignment]
    headed: bool = os.getenv("HEADED", "false").lower() in {"1", "true", "yes", "on"}
    slow_mo: int = int(os.getenv("SLOW_MO", "0"))
    timeout: int = int(os.getenv("TIMEOUT", "10000"))
    screenshot_dir: Path = PROJECT_ROOT / "reports" / "screenshots"

    amazon_email: str | None = os.getenv("AMAZON_EMAIL")
    amazon_password: str | None = os.getenv("AMAZON_PASSWORD")
    amazon_invalid_email: str = os.getenv("AMAZON_INVALID_EMAIL", "invalid@test.com")
    amazon_invalid_password: str = os.getenv("AMAZON_INVALID_PASSWORD", "wrongpass123")


config = Config()

# Ensure screenshot directory exists at import time for convenience
config.screenshot_dir.mkdir(parents=True, exist_ok=True)
