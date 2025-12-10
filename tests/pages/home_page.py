from __future__ import annotations

from typing import TYPE_CHECKING

from tests.pages.base_page import BasePage

if TYPE_CHECKING:
    from tests.pages.login_page import LoginPage


class HomePage(BasePage):
    """Amazon India landing page helpers."""

    SIGN_IN_LINK = "#nav-link-accountList"

    def load(self) -> None:
        self.goto(self.settings.base_url)
        self.page.wait_for_load_state("domcontentloaded")

    def go_to_login(self) -> "LoginPage":
        self.wait_for_selector(self.SIGN_IN_LINK)
        self.click(self.SIGN_IN_LINK)
        from tests.pages.login_page import LoginPage

        login_page = LoginPage(self.page, self.settings)
        login_page.wait_for_selector(LoginPage.EMAIL_INPUT)
        return login_page
