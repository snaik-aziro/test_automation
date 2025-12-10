from playwright.sync_api import expect

from amazon_automation.pages.base_page import BasePage


class HomePage(BasePage):
    """Interactions for the Amazon India landing page."""

    ACCOUNT_AND_LISTS = "#nav-link-accountList"

    def open(self) -> None:
        self.navigate("/")
        expect(self.page).to_have_url(self.settings.base_url)

    def open_sign_in(self) -> None:
        """Open the Amazon sign-in page via the account menu."""
        self.page.locator(self.ACCOUNT_AND_LISTS).click()
        expect(self.page).to_have_url(lambda url: "signin" in url)

