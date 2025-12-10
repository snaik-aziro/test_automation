"""Base Page Object utilities shared by all Amazon pages."""

from __future__ import annotations

from typing import Optional

from playwright.sync_api import Page

from amazon_framework.config.settings import Settings, get_settings


class BasePage:
    """Wraps the Playwright `Page` with convenience helpers."""

    def __init__(
        self,
        page: Page,
        settings: Optional[Settings] = None,
    ) -> None:
        self.page = page
        self.settings = settings or get_settings()

    @property
    def base_url(self) -> str:
        return self.settings.base_url.rstrip("/")

    def open(self, path: str = "/") -> "BasePage":
        """Navigate to a path relative to the configured base URL."""
        target = path if path.startswith("http") else f"{self.base_url}/{path.lstrip('/')}"
        self.page.goto(target, wait_until="domcontentloaded")
        return self

    def wait_for_idle(self) -> None:
        """Ensures the page finished loading network activity."""
        self.page.wait_for_load_state("networkidle")

    def clear_and_type(self, selector: str, value: str) -> None:
        """Clears an input before typing to avoid stale values."""
        locator = self.page.locator(selector)
        locator.click()
        locator.fill(value)

    def click(self, selector: str) -> None:
        self.page.locator(selector).click()

    def is_visible(self, selector: str) -> bool:
        return self.page.locator(selector).is_visible(timeout=self.settings.default_timeout)
