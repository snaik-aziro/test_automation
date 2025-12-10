from playwright.sync_api import expect

from amazon_automation.pages.base_page import BasePage


class LoginPage(BasePage):
    """Interactions specific to the Amazon login page."""

    EMAIL_INPUT = "#ap_email"
    CONTINUE_BUTTON = "#continue"
    ERROR_MESSAGE = "#auth-error-message-box .a-list-item"
    NEED_HELP_LINK = "a#auth-fpp-link-bottom"

    def enter_username(self, username: str) -> None:
        self.page.locator(self.EMAIL_INPUT).fill(username)

    def submit(self) -> None:
        self.page.locator(self.CONTINUE_BUTTON).click()

    def login_with_username(self, username: str) -> None:
        self.enter_username(username)
        self.submit()

    def expect_error_message_contains(self, expected: str) -> None:
        error = self.page.locator(self.ERROR_MESSAGE)
        expect(error).to_be_visible()
        expect(error).to_contain_text(expected)

    def expect_need_help_visible(self) -> None:
        expect(self.page.locator(self.NEED_HELP_LINK)).to_be_visible()

