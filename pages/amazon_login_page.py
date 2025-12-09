"""Page object representing the Amazon India login experience."""
from __future__ import annotations

from playwright.sync_api import Page

from config.config import config
from pages.base_page import BasePage
from utils.helpers import log


class AmazonLoginPage(BasePage):
    """Encapsulates interactions with Amazon's login UI."""

    # Primary locators
    ACCOUNT_AND_LISTS = "#nav-link-accountList"
    SIGN_IN_BUTTON = "a#nav-link-accountList"
    EMAIL_INPUT = "input#ap_email"
    CONTINUE_BUTTON = "input#continue"
    PASSWORD_INPUT = "input#ap_password"
    SUBMIT_BUTTON = "input#signInSubmit"
    ERROR_SELECTORS = (
        "div#auth-error-message-box .a-alert-content",
        "div#auth-warning-message-box .a-alert-content",
        "#auth-email-missing-alert .a-alert-content",
        "#auth-password-missing-alert .a-alert-content",
    )
    HELLO_BANNER = "#nav-link-accountList-nav-line-1"

    def __init__(self, page: Page) -> None:
        super().__init__(page, name="AmazonLoginPage")

    def navigate_to_login(self) -> None:
        """Load the Amazon homepage and open the login form."""
        self.navigate(config.base_url)
        self.click_account_and_lists()

    def click_account_and_lists(self) -> None:
        """Open the account dropdown to expose the sign-in button."""
        log("Opening Account & Lists dropdown")
        self.page.hover(self.ACCOUNT_AND_LISTS, timeout=self.timeout)
        self.click(self.SIGN_IN_BUTTON)

    def enter_email_or_phone(self, email: str) -> None:
        """Populate the login identifier field."""
        self.type_text(self.EMAIL_INPUT, email)

    def click_continue(self) -> None:
        self.click(self.CONTINUE_BUTTON)

    def enter_password(self, password: str) -> None:
        self.type_text(self.PASSWORD_INPUT, password)

    def click_sign_in(self) -> None:
        self.click(self.SUBMIT_BUTTON)

    def is_logged_in(self) -> bool:
        """Return True if greeting banner contains the user's name."""
        return self.is_visible(self.HELLO_BANNER)

    def get_account_banner_text(self) -> str:
        """Return the text shown in the navigation greeting area."""
        if self.is_visible(self.HELLO_BANNER):
            return self.get_text(self.HELLO_BANNER)
        return ""

    def get_error_message(self) -> str:
        """Return the first visible error message if available."""
        for selector in self.ERROR_SELECTORS:
            if self.is_visible(selector):
                return self.get_text(selector)
        return ""
