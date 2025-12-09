"""UI test coverage for Amazon India's login flow."""
from __future__ import annotations

import pytest

from pages.amazon_login_page import AmazonLoginPage
from utils import helpers


@pytest.mark.ui
def test_successful_login(page, valid_email, valid_password):
    login_page = AmazonLoginPage(page)
    login_page.navigate_to_login()
    login_page.enter_email_or_phone(valid_email)
    login_page.click_continue()
    login_page.enter_password(valid_password)
    login_page.click_sign_in()

    assert login_page.is_logged_in(), "Expected to see account greeting after login"


@pytest.mark.ui
def test_login_with_invalid_email(page, invalid_email):
    login_page = AmazonLoginPage(page)
    login_page.navigate_to_login()
    login_page.enter_email_or_phone(invalid_email)
    login_page.click_continue()

    message = login_page.get_error_message().lower()
    helpers.assert_contains(message, "cannot find")


@pytest.mark.ui
def test_login_with_invalid_password(page, valid_email, invalid_password):
    login_page = AmazonLoginPage(page)
    login_page.navigate_to_login()
    login_page.enter_email_or_phone(valid_email)
    login_page.click_continue()
    login_page.enter_password(invalid_password)
    login_page.click_sign_in()

    message = login_page.get_error_message().lower()
    helpers.assert_contains(message, "incorrect")


@pytest.mark.ui
def test_login_with_empty_email_field(page):
    login_page = AmazonLoginPage(page)
    login_page.navigate_to_login()
    login_page.click_continue()

    message = login_page.get_error_message().lower()
    helpers.assert_contains(message, "enter your email")


@pytest.mark.ui
def test_login_with_empty_password_field(page, valid_email):
    login_page = AmazonLoginPage(page)
    login_page.navigate_to_login()
    login_page.enter_email_or_phone(valid_email)
    login_page.click_continue()
    login_page.click_sign_in()

    message = login_page.get_error_message().lower()
    helpers.assert_contains(message, "enter your password")
