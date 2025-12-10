"""Common helpers shared by all Amazon page objects."""

from __future__ import annotations

from playwright.sync_api import Page

from amazon_automation.config.settings import settings
from amazon_automation.utils.logger import get_logger


class BasePage:
    """Base class that wraps common Playwright helpers."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.logger = get_logger(self.__class__.__name__)

    def goto(self, url: str, *, wait_until: str = "domcontentloaded") -> None:
        self.logger.info("Navigating to %s", url)
        self.page.goto(url, wait_until=wait_until)

    def wait_for_idle(self, timeout: int | None = None) -> None:
        """Pause until the network is quiet to reduce flakiness."""
        effective_timeout = timeout or settings.default_timeout
        self.page.wait_for_load_state("networkidle", timeout=effective_timeout)

    def current_url(self) -> str:
        return self.page.url
