"""Page Object for the Amazon India login experience."""

from __future__ import annotations

import re

from playwright.sync_api import Locator, expect

from amazon_automation.config.settings import settings
from amazon_automation.pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_INPUT = "#ap_email"
    CONTINUE_BUTTON = "#continue"
    PASSWORD_INPUT = "#ap_password"
    SIGN_IN_BUTTON = "#signInSubmit"
    ERROR_BOX = "#auth-error-message-box"
    ERROR_HEADER = "#auth-error-message-box h4"
    ERROR_BODY_ITEM = "#auth-error-message-box .a-list-item"

    def load(self) -> None:
        self.logger.info("Loading Amazon sign-in page")
        self.goto(settings.login_url)
        expect(self.page).to_have_url(re.compile(r"https://www\.amazon\.in/ap/signin"))
        expect(self.page.locator(self.EMAIL_INPUT)).to_be_visible()

    def enter_email(self, email: str) -> None:
        self.logger.info("Entering email/mobile")
        self.page.fill(self.EMAIL_INPUT, email)

    def submit_email(self) -> None:
        self.logger.info("Submitting email/mobile step")
        self.page.click(self.CONTINUE_BUTTON)

    def enter_password(self, password: str) -> None:
        self.logger.info("Entering password")
        self.page.fill(self.PASSWORD_INPUT, password)

    def submit_password(self) -> None:
        self.logger.info("Submitting password step")
        self.page.click(self.SIGN_IN_BUTTON)

    def wait_for_error(self) -> Locator:
        error_container = self.page.locator(self.ERROR_BOX)
        expect(error_container).to_be_visible()
        return error_container

    def error_header_text(self) -> str:
        return self.page.locator(self.ERROR_HEADER).inner_text().strip()

    def error_body_text(self) -> str:
        return self.page.locator(self.ERROR_BODY_ITEM).inner_text().strip()
