from __future__ import annotations

from typing import Literal, Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration for Playwright test sessions."""

    base_url: str = "https://www.amazon.in/"
    browser_name: Literal["chromium", "firefox", "webkit"] = "chromium"
    headless: bool = True
    slow_mo_ms: int = 0
    viewport_width: int = 1366
    viewport_height: int = 768
    default_timeout: int = 10000
    trace: Literal["off", "on", "retain-on-failure"] = "retain-on-failure"
    video: Literal["off", "on", "retain-on-failure"] = "off"
    screenshot: Literal["off", "only-on-failure", "on"] = "only-on-failure"
    user_email: Optional[str] = None
    user_password: Optional[str] = None

    model_config = SettingsConfigDict(env_file=".env", env_prefix="AMZN_", extra="ignore")

    @property
    def viewport(self) -> dict[str, int]:
        return {"width": self.viewport_width, "height": self.viewport_height}

    def launch_options(self) -> dict[str, object]:
        return {
            "headless": self.headless,
            "slow_mo": self.slow_mo_ms,
        }

    def context_options(self) -> dict[str, object]:
        return {
            "viewport": self.viewport,
            "base_url": self.base_url,
            "locale": "en-IN",
            "timezone_id": "Asia/Kolkata",
            "accept_downloads": True,
            "record_video_dir": "artifacts/video" if self.video != "off" else None,
        }
