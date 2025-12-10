from amazon_automation.config.settings import Settings
from amazon_automation.pages.home_page import HomePage
from amazon_automation.pages.login_page import LoginPage

ERROR_UNKNOWN_ACCOUNT = "We cannot find an account"
ERROR_EMPTY_USERNAME = "Enter your email or mobile phone number"


def test_invalid_username_shows_error(home_page: HomePage, login_page: LoginPage, settings: Settings, logger) -> None:
    logger.info("Running invalid username test for %s", settings.invalid_username)
    home_page.open()
    home_page.open_sign_in()
    login_page.expect_need_help_visible()
    login_page.login_with_username(settings.invalid_username)
    login_page.expect_error_message_contains(ERROR_UNKNOWN_ACCOUNT)


def test_empty_username_validation(home_page: HomePage, login_page: LoginPage, logger) -> None:
    logger.info("Running empty username validation test")
    home_page.open()
    home_page.open_sign_in()
    login_page.submit()
    login_page.expect_error_message_contains(ERROR_EMPTY_USERNAME)

