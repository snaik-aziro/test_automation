"""Pytest fixtures for the Amazon UI automation test suite."""

from __future__ import annotations

from typing import Generator

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, sync_playwright

from amazon_automation.config.settings import settings
from amazon_automation.utils.logger import get_logger

LOGGER = get_logger(__name__)


SUPPORTED_BROWSERS = {"chromium", "firefox", "webkit"}


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--browser",
        action="store",
        default=settings.browser_name,
        choices=sorted(SUPPORTED_BROWSERS),
        help="Choose the browser engine Playwright should launch.",
    )
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Run the tests with a visible browser window.",
    )
    parser.addoption(
        "--slowmo",
        action="store",
        type=int,
        default=settings.slow_mo,
        help="Slow down Playwright actions by N milliseconds.",
    )


@pytest.fixture(scope="session")
def browser(pytestconfig: pytest.Config) -> Generator[Browser, None, None]:
    headed = pytestconfig.getoption("--headed") or not settings.headless
    slow_mo = pytestconfig.getoption("--slowmo") or settings.slow_mo
    browser_name = pytestconfig.getoption("--browser")

    if browser_name not in SUPPORTED_BROWSERS:
        raise pytest.UsageError(
            f"Unsupported browser '{browser_name}'. Choose from {', '.join(SUPPORTED_BROWSERS)}."
        )

    LOGGER.info(
        "Launching %s browser | headed=%s | slow_mo=%sms",
        browser_name,
        headed,
        slow_mo,
    )

    with sync_playwright() as playwright:
        browser_type = getattr(playwright, browser_name)
        launched_browser = browser_type.launch(headless=not headed, slow_mo=slow_mo)
        yield launched_browser
        LOGGER.info("Closing browser")
        launched_browser.close()


@pytest.fixture()
def context(browser: Browser) -> Generator[BrowserContext, None, None]:
    context = browser.new_context(
        locale=settings.locale,
        viewport={"width": settings.viewport_width, "height": settings.viewport_height},
    )
    context.set_default_timeout(settings.default_timeout)
    context.set_default_navigation_timeout(settings.default_timeout)
    yield context
    context.close()


@pytest.fixture()
def page(context: BrowserContext) -> Generator[Page, None, None]:
    page = context.new_page()
    yield page
    page.close()
