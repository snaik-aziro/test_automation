"""Base class providing helpers shared across page objects."""
from __future__ import annotations

from playwright.sync_api import Page, Locator, expect

from amazon_ui_automation.config import settings


class BasePage:
    """Common Playwright helpers for derived page objects."""

    def __init__(self, page: Page) -> None:
        self.page = page
        # Apply suite-level timeout preference to every page
        self.page.set_default_timeout(settings.default_timeout)

    def open(self, url: str) -> None:
        self.page.goto(url, wait_until="domcontentloaded")

    def visible(self, locator: Locator) -> None:
        expect(locator).to_be_visible()

    def text_contains(self, locator: Locator, text: str) -> None:
        expect(locator).to_contain_text(text)

    def click(self, locator: Locator) -> None:
        locator.click()

    def fill(self, locator: Locator, value: str) -> None:
        locator.fill(value)
