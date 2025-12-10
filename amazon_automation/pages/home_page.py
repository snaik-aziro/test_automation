"""Page Object for the Amazon India home page."""

from __future__ import annotations

from playwright.sync_api import expect

from amazon_automation.config.settings import settings
from amazon_automation.pages.base_page import BasePage


class HomePage(BasePage):
    ACCOUNT_LIST_LINK = "#nav-link-accountList"

    def load(self) -> None:
        self.goto(settings.base_url)
        expect(self.page.locator(self.ACCOUNT_LIST_LINK)).to_be_visible()
        self.logger.info("Amazon home page loaded")

    def open_sign_in(self) -> None:
        """Click the Account & Lists link to reach the sign-in page."""
        self.logger.info("Opening the Amazon sign-in page from the navigation bar")
        self.page.click(self.ACCOUNT_LIST_LINK)
