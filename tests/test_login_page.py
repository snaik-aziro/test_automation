"""End-to-end checks for the Amazon India Sign-In page."""

from __future__ import annotations

import pytest
from playwright.sync_api import Page, expect

from amazon_framework.config.settings import Settings
from amazon_framework.pages.landing_page import LandingPage
from amazon_framework.pages.login_page import LoginPage
from amazon_framework.utils.data_loader import JsonDataLoader

data = JsonDataLoader().load("login_test_data.json")


@pytest.mark.ui
def test_blank_identifier_validation(login_page: LoginPage) -> None:
    login_page.submit_identifier("")
    errors = " ".join(login_page.error_messages())
    assert data["blank_email_error"] in errors


@pytest.mark.ui
@pytest.mark.parametrize(
    "fixture_key",
    ["malformed_identifier", "unknown_identifier"],
)
def test_invalid_identifier_errors(login_page: LoginPage, fixture_key: str) -> None:
    fixture = data[fixture_key]
    login_page.submit_identifier(fixture["value"])
    errors = " ".join(login_page.error_messages())
    assert fixture["expected_substring"] in errors


@pytest.mark.ui
def test_need_help_menu_lists_support_links(login_page: LoginPage) -> None:
    options = login_page.need_help_options()
    assert "Forgot password?" in options
    assert "Other issues with Sign-In" in options


@pytest.mark.ui
def test_create_account_link_navigates(page: Page, settings: Settings) -> None:
    login_page = LoginPage(page, settings).open_login()
    login_page.navigate_to_registration()
    expect(page).to_have_url("**/ap/register*")


@pytest.mark.ui
def test_navigation_from_home_page(page: Page, settings: Settings) -> None:
    landing_page = LandingPage(page, settings).open_home()
    login_page = landing_page.go_to_login()
    expect(page).to_have_url("**/ap/signin*")
    assert login_page.is_create_account_visible()
