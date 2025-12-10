"""UI tests validating the Amazon India login experience."""

from __future__ import annotations

import pytest
from playwright.sync_api import Page, expect

from amazon_automation.config.settings import settings
from amazon_automation.pages.home_page import HomePage
from amazon_automation.pages.login_page import LoginPage


@pytest.mark.ui
def test_user_can_reach_login_from_home(page: Page) -> None:
    home_page = HomePage(page)
    home_page.load()
    home_page.open_sign_in()

    expect(page).to_have_url(lambda url: url.startswith(settings.login_url.split("?", 1)[0]))


@pytest.mark.ui
def test_invalid_email_triggers_error(page: Page) -> None:
    login_page = LoginPage(page)
    login_page.load()
    login_page.enter_email(settings.username)
    login_page.submit_email()

    login_page.wait_for_error()
    error_header = login_page.error_header_text()
    error_body = login_page.error_body_text()

    assert "problem" in error_header.lower()
    assert any(
        phrase in error_body.lower()
        for phrase in ["cannot find an account", "enter your email", "check your mobile number"]
    )
