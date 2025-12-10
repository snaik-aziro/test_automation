from __future__ import annotations

from tests.pages.base_page import BasePage


class LoginPage(BasePage):
    """Encapsulates interactions with the Amazon login form."""

    EMAIL_INPUT = "#ap_email"
    CONTINUE_BUTTON = "#continue"
    PASSWORD_INPUT = "#ap_password"
    SIGN_IN_BUTTON = "#signInSubmit"
    ERROR_MESSAGE = "#auth-error-message-box .a-list-item"
    ALERT_CONTENT = "div.a-alert-content"

    def is_loaded(self) -> bool:
        return self.is_visible(self.EMAIL_INPUT)

    def enter_email(self, email: str) -> None:
        self.wait_for_selector(self.EMAIL_INPUT)
        self.fill(self.EMAIL_INPUT, email)

    def continue_to_password(self) -> None:
        self.wait_for_selector(self.CONTINUE_BUTTON)
        self.click(self.CONTINUE_BUTTON)

    def enter_password(self, password: str) -> None:
        self.wait_for_selector(self.PASSWORD_INPUT)
        self.fill(self.PASSWORD_INPUT, password)

    def submit(self) -> None:
        self.click(self.SIGN_IN_BUTTON)

    def login(self, email: str, password: str) -> None:
        self.enter_email(email)
        self.continue_to_password()
        self.enter_password(password)
        self.submit()

    def error_message(self) -> str:
        if self.is_visible(self.ERROR_MESSAGE):
            return self.text_content(self.ERROR_MESSAGE)
        if self.is_visible(self.ALERT_CONTENT):
            return self.text_content(self.ALERT_CONTENT)
        return ""
