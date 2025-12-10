"""Amazon India landing page interactions."""

from __future__ import annotations

from playwright.sync_api import expect

from amazon_framework.pages.base_page import BasePage


class LandingPage(BasePage):
    """Home page entry point for navigation to Sign In."""

    SIGN_IN_LINK = "#nav-link-accountList"
    SEARCH_BAR = "#twotabsearchtextbox"

    def open_home(self) -> "LandingPage":
        super().open("/")
        expect(self.page.locator(self.SEARCH_BAR)).to_be_visible()
        return self

    def go_to_login(self):
        self.click(self.SIGN_IN_LINK)
        self.wait_for_idle()
        from amazon_framework.pages.login_page import LoginPage  # lazy import to avoid cycle

        return LoginPage(self.page, self.settings)
