"""Page object covering the Amazon India login experience."""
from __future__ import annotations

from urllib.parse import urljoin, urlsplit

from playwright.sync_api import (
    Locator,
    Page,
    TimeoutError as PlaywrightTimeoutError,
    expect,
)

from amazon_ui_automation.config import settings
from amazon_ui_automation.pages.base_page import BasePage


class LoginPage(BasePage):
    """Encapsulates actions and assertions for the login screen."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        parsed = urlsplit(settings.base_url)
        origin = f"{parsed.scheme}://{parsed.netloc}"
        self.home_url = settings.base_url if parsed.path in ("", "/") else f"{origin}/"
        if not self.home_url.endswith("/"):
            self.home_url += "/"
        self.sign_in_link: Locator = self.page.locator("#nav-link-accountList")
        self.identifier_input: Locator = self.page.locator("#ap_email_login")
        self.continue_button: Locator = self.page.locator("#continue")
        self.logo: Locator = self.page.locator(".a-icon.a-icon-logo")
        self.country_prompt: Locator = self.page.locator("#claim-input-dropdown .a-dropdown-prompt")
        self.visible_error: Locator = self.page.locator(
            "#empty-claim-alert:not(.aok-hidden) .a-alert-content, "
            "#invalid-email-alert:not(.aok-hidden) .a-alert-content, "
            "#invalid-phone-alert:not(.aok-hidden) .a-alert-content, "
            "#error-alert:not(.aok-hidden) .a-alert-content",
        )
        self.sign_in_url = urljoin(settings.base_url, settings.sign_in_path)

    def load(self) -> None:
        """Navigate to the login page, falling back to the Account & Lists menu when needed."""
        self.open(settings.base_url)
        self._ensure_login_form_visible()

    def _ensure_login_form_visible(self) -> None:
        try:
            self.identifier_input.wait_for(state="visible", timeout=5000)
        except PlaywrightTimeoutError:
            if not self.sign_in_link.count():
                self.page.goto(self.home_url, wait_until="domcontentloaded")
            if self.sign_in_link.count():
                self.sign_in_link.first.click()
                self.page.wait_for_load_state("domcontentloaded")
            else:
                self.page.goto(self.sign_in_url, wait_until="domcontentloaded")
            self.identifier_input.wait_for(state="visible", timeout=10000)
        expect(self.identifier_input).to_be_visible()

    def submit_identifier(self, identifier: str | None = None) -> None:
        if identifier is not None:
            self.identifier_input.fill(identifier)
        self.continue_button.click()

    def get_error_message(self) -> str:
        expect(self.visible_error.first).to_be_visible()
        return self.visible_error.first.inner_text().strip()

    def get_selected_country_prompt(self) -> str:
        return self.country_prompt.inner_text().strip()
