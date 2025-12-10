from pathlib import Path
from urllib.parse import urljoin

from playwright.sync_api import Page, expect

from amazon_automation.config.settings import Settings


SCREENSHOT_DIR = Path("screenshots")
SCREENSHOT_DIR.mkdir(exist_ok=True)


class BasePage:
    """Common functionality shared by all page objects."""

    def __init__(self, page: Page, settings: Settings) -> None:
        self.page = page
        self.settings = settings
        self.page.set_default_timeout(settings.default_timeout)

    def navigate(self, path: str = "") -> None:
        target_url = urljoin(self.settings.base_url, path)
        self.page.goto(target_url)

    def take_screenshot(self, name: str) -> str:
        """Capture screenshots for debugging."""
        path = SCREENSHOT_DIR / f"{name}.png"
        self.page.screenshot(path=str(path), full_page=True)
        return str(path)

    def expect_url_contains(self, value: str) -> None:
        expect(self.page).to_have_url(lambda url: value in url)

