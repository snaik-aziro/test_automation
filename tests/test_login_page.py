"""UI tests that exercise the Amazon India login page."""

from __future__ import annotations

import pytest
from pages.amazon_login_page import AmazonLoginPage

INVALID_EMAIL = "does-not-exist+automation@example.com"


def test_login_page_renders_core_elements(amazon_login_page: AmazonLoginPage) -> None:
    """Verify the login page loads the identifier step controls."""
    assert amazon_login_page.locator(AmazonLoginPage.EMAIL_INPUT).is_visible()
    assert amazon_login_page.locator(AmazonLoginPage.CONTINUE_BUTTON).is_visible()
    assert "Sign in" in amazon_login_page.locator(AmazonLoginPage.LOGIN_HEADER).inner_text()


def test_invalid_email_shows_descriptive_error(amazon_login_page: AmazonLoginPage) -> None:
    """Ensure an unknown email/phone results in the correct inline error."""
    error_text = amazon_login_page.login_with_email_only(INVALID_EMAIL)
    assert error_text, "Expected an error banner when using an unknown email"
    assert "problem" in error_text.lower() or "cannot find an account" in error_text.lower()


@pytest.mark.requires_credentials
def test_invalid_password_flow_requires_real_account(
    page, credentials
) -> None:
    """Drive the password challenge to ensure validation message appears."""
    username = credentials.get("username")
    if not username:
        pytest.skip("Set AMAZON_USERNAME to run password validation scenarios.")

    login_page = AmazonLoginPage(page)
    login_page.open()

    error_text = login_page.login_with_password(username, "DefinitelyWrongPassword!123")
    assert error_text, "Expected error text after entering an incorrect password"
    assert "password" in error_text.lower()
