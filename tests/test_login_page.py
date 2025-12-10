"""End-to-end checks for the Amazon India login page."""
from __future__ import annotations

import pytest

from amazon_ui_automation.pages.login_page import LoginPage


@pytest.mark.smoke
def test_login_page_displays_logo_and_cta(login_page: LoginPage) -> None:
    """Core UI components should be visible on load."""
    login_page.visible(login_page.logo)
    login_page.visible(login_page.continue_button)


def test_continue_without_email_shows_required_error(login_page: LoginPage) -> None:
    login_page.submit_identifier("")
    error = login_page.get_error_message()
    assert "mobile number or email" in error


def test_invalid_email_shows_format_error(login_page: LoginPage) -> None:
    login_page.submit_identifier("invalid-email")
    error = login_page.get_error_message()
    assert "invalid email address" in error.lower()


def test_country_code_prompt_defaults_to_india(login_page: LoginPage) -> None:
    prompt = login_page.get_selected_country_prompt()
    assert "+91" in prompt or "IN" in prompt
