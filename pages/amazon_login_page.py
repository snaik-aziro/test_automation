"""Page Object Model for the Amazon India login experience."""

from __future__ import annotations

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError, expect

from config.settings import settings
from core.base_page import BasePage


class AmazonLoginPage(BasePage):
    """Encapsulates interactions with https://www.amazon.in/ap/signin."""

    EMAIL_INPUT = "#ap_email"
    CONTINUE_BUTTON = "#continue"
    PASSWORD_INPUT = "#ap_password"
    SIGN_IN_BUTTON = "#signInSubmit"
    ERROR_BOX = "div.a-alert-content"
    ERROR_TITLE = ".a-box-inner h4"
    LOGIN_HEADER = "h1.a-spacing-small"

    def open(self) -> None:
        """Navigate to the login screen and assert it loaded."""
        self.visit(settings.login_path)
        expect(self.locator(self.LOGIN_HEADER)).to_have_text(
            ["Sign in"], timeout=settings.default_timeout
        )
        self.expect_visible(self.EMAIL_INPUT)
        self.expect_visible(self.CONTINUE_BUTTON)

    def enter_email(self, email: str) -> None:
        self.fill(self.EMAIL_INPUT, email)

    def submit_email(self) -> None:
        self.click(self.CONTINUE_BUTTON)
        self.wait_for_network_idle()

    def enter_password(self, password: str) -> None:
        self.fill(self.PASSWORD_INPUT, password)

    def submit_password(self) -> None:
        self.click(self.SIGN_IN_BUTTON)
        self.wait_for_network_idle()

    def is_password_step_visible(self) -> bool:
        try:
            return self.locator(self.PASSWORD_INPUT).is_visible(timeout=3000)
        except PlaywrightTimeoutError:
            return False

    def get_error_text(self) -> str:
        """Return the concatenated error box text if present."""
        error_box = self.locator(self.ERROR_BOX).first
        if not error_box.is_visible(timeout=2000):
            return ""
        title = self.locator(self.ERROR_TITLE).first
        title_text = title.inner_text().strip() if title.count() else ""
        body_text = error_box.inner_text().strip()
        return f"{title_text} {body_text}".strip()

    def login_with_email_only(self, email: str) -> str:
        """Helper that inputs an email and returns the resulting error text."""
        self.enter_email(email)
        self.submit_email()
        return self.get_error_text()

    def login_with_password(self, email: str, password: str) -> str:
        """Full login helper returning any surfaced error message."""
        self.enter_email(email)
        self.submit_email()
        if self.is_password_step_visible():
            self.enter_password(password)
            self.submit_password()
        return self.get_error_text()
