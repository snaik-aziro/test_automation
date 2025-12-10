"""Amazon India login page object."""

from __future__ import annotations

from typing import List

from playwright.sync_api import expect

from amazon_framework.pages.base_page import BasePage


class LoginPage(BasePage):
    """Encapsulates the Sign-In flow for Amazon India."""

    EMAIL_INPUT = "#ap_email"
    CONTINUE_BUTTON = "#continue"
    ERROR_BOX = "#auth-error-message-box .a-list-item"
    NEED_HELP_BUTTON_NAME = "Need help?"
    NEED_HELP_CONTAINER = "#auth-fpp-container"
    CREATE_ACCOUNT_LINK = "#createAccountSubmit"
    HEADER_TITLE = "h1"

    def open_login(self) -> "LoginPage":
        super().open("/ap/signin")
        expect(self.page.locator(self.HEADER_TITLE)).to_have_text("Sign in")
        return self

    def submit_identifier(self, value: str) -> None:
        self.clear_and_type(self.EMAIL_INPUT, value)
        self.click(self.CONTINUE_BUTTON)
        self.wait_for_idle()

    def error_messages(self) -> List[str]:
        locator = self.page.locator(self.ERROR_BOX)
        if locator.count() == 0:
            return []
        return locator.all_inner_texts()

    def need_help_options(self) -> List[str]:
        self.page.get_by_role("button", name=self.NEED_HELP_BUTTON_NAME).click()
        container = self.page.locator(self.NEED_HELP_CONTAINER)
        expect(container).to_be_visible()
        return [text.strip() for text in container.locator("a").all_inner_texts()]

    def is_create_account_visible(self) -> bool:
        return self.page.locator(self.CREATE_ACCOUNT_LINK).is_visible()

    def navigate_to_registration(self) -> None:
        with self.page.expect_url("**/ap/register*"):
            self.click(self.CREATE_ACCOUNT_LINK)
