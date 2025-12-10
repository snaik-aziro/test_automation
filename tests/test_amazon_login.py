from __future__ import annotations

import re

import pytest

from config.settings import Settings
from tests.data.login_data import INVALID_CREDENTIALS, load_valid_credentials
from tests.pages.login_page import LoginPage


def test_login_page_is_reachable(login_page: LoginPage) -> None:
    assert login_page.is_loaded(), "Login page did not render the email field"


def test_empty_email_shows_validation(login_page: LoginPage) -> None:
    login_page.continue_to_password()
    error = login_page.error_message()
    assert "enter your mobile" in error.lower()


@pytest.mark.parametrize(
    "identifier",
    [
        INVALID_CREDENTIALS.email,
        "123456",
    ],
)
def test_invalid_email_or_mobile_shows_error(login_page: LoginPage, identifier: str) -> None:
    login_page.enter_email(identifier)
    login_page.continue_to_password()
    error = login_page.error_message().lower()
    pattern = re.compile(r"cannot find an account|enter your mobile")
    assert pattern.search(error), f"Unexpected validation message: {error}"


@pytest.mark.login
def test_valid_email_prompts_for_password(login_page: LoginPage, settings: Settings) -> None:
    creds = load_valid_credentials(settings)
    if not creds:
        pytest.skip("Set AMZN_USER_EMAIL/AMZN_USER_PASSWORD to run this test")

    login_page.enter_email(creds.email)
    login_page.continue_to_password()
    assert login_page.is_visible(LoginPage.PASSWORD_INPUT)
