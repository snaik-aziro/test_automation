"""Base abstractions shared by all page objects."""

from __future__ import annotations

from urllib.parse import urljoin

from playwright.sync_api import Locator, Page, expect

from config.settings import settings
from core.logger import get_logger


class BasePage:
    """Shared helper methods for interacting with Playwright pages."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.logger = get_logger(self.__class__.__name__)

    def visit(self, path: str = "") -> None:
        """Navigate to the provided path relative to the base URL."""
        target_url = urljoin(settings.base_url, path)
        self.logger.info("Navigating to %s", target_url)
        self.page.goto(target_url, wait_until="domcontentloaded")

    def wait_for_url_fragment(self, fragment: str, timeout: float | None = None) -> None:
        """Block until the browser URL contains the provided fragment."""
        self.logger.info("Waiting for fragment '%s' in URL", fragment)
        self.page.wait_for_url(f"**{fragment}**", timeout=timeout)

    def locator(self, selector: str) -> Locator:
        """Return a locator for the provided selector."""
        return self.page.locator(selector)

    def click(self, selector: str) -> None:
        self.logger.info("Click -> %s", selector)
        self.locator(selector).click()

    def fill(self, selector: str, text: str) -> None:
        self.logger.info("Fill -> %s", selector)
        self.locator(selector).fill(text)

    def expect_visible(self, selector: str) -> None:
        expect(self.locator(selector)).to_be_visible()

    def expect_hidden(self, selector: str) -> None:
        expect(self.locator(selector)).to_be_hidden()

    def wait_for_network_idle(self) -> None:
        self.logger.info("Waiting for network idle")
        self.page.wait_for_load_state("networkidle")
