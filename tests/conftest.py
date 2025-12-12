"""Global Pytest fixtures for the Playwright framework."""

from __future__ import annotations

from collections.abc import Generator
from typing import Dict

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from config.settings import settings
from core.logger import get_logger
from pages.amazon_login_page import AmazonLoginPage

LOGGER = get_logger(__name__)


@pytest.fixture(scope="session")
def playwright_instance() -> Generator[Playwright, None, None]:
    """Start a single Playwright instance for the full test session."""
    LOGGER.info("Starting Playwright")
    with sync_playwright() as playwright:
        yield playwright
    LOGGER.info("Stopping Playwright")


def _launch_browser(playwright: Playwright) -> Browser:
    browser_factory = getattr(playwright, settings.browser.name)
    LOGGER.info(
        "Launching %s (headless=%s, slow_mo=%sms)",
        settings.browser.name,
        settings.browser.headless,
        settings.browser.slow_mo,
    )
    return browser_factory.launch(
        headless=settings.browser.headless,
        slow_mo=settings.browser.slow_mo,
    )


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright) -> Generator[Browser, None, None]:
    browser = _launch_browser(playwright_instance)
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def context(browser: Browser) -> Generator[BrowserContext, None, None]:
    LOGGER.info("Creating isolated browser context")
    context = browser.new_context(
        base_url=settings.base_url,
        locale=settings.locale,
        viewport={"width": settings.viewport_width, "height": settings.viewport_height},
        ignore_https_errors=True,
    )
    context.set_default_timeout(settings.default_timeout)
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Generator[Page, None, None]:
    page = context.new_page()
    yield page
    page.close()


@pytest.fixture(scope="function")
def amazon_login_page(page: Page) -> Generator[AmazonLoginPage, None, None]:
    login_page = AmazonLoginPage(page)
    login_page.open()
    yield login_page


@pytest.fixture(scope="session")
def credentials() -> Dict[str, str]:
    """Expose credentials loaded from env for tests that need them."""
    return {"username": settings.username, "password": settings.password}
