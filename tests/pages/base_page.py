from __future__ import annotations

from playwright.sync_api import Locator, Page

from config.settings import Settings


class BasePage:
    """Shared functionality for all Amazon page objects."""

    def __init__(self, page: Page, settings: Settings) -> None:
        self.page = page
        self.settings = settings
        self.page.set_default_timeout(settings.default_timeout)

    def goto(self, url: str | None = None) -> None:
        self.page.goto(url or self.settings.base_url)

    def locator(self, selector: str) -> Locator:
        return self.page.locator(selector)

    def click(self, selector: str) -> None:
        self.locator(selector).click()

    def fill(self, selector: str, value: str) -> None:
        locator = self.locator(selector)
        locator.fill(value)

    def text_content(self, selector: str) -> str:
        return self.locator(selector).inner_text().strip()

    def is_visible(self, selector: str) -> bool:
        return self.locator(selector).is_visible()

    def wait_for_selector(self, selector: str) -> Locator:
        locator = self.locator(selector)
        locator.wait_for(state="visible")
        return locator
