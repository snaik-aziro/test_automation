"""
Global pytest fixtures for the Playwright test suite.
"""

from __future__ import annotations

from collections.abc import Generator

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from pages.example_page import ExamplePage


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--browser",
        action="store",
        default="chromium",
        choices=["chromium", "firefox", "webkit"],
        help="Browser engine to use for UI tests.",
    )
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Run browsers in headed mode for debugging.",
    )
    parser.addoption(
        "--base-url",
        action="store",
        default="https://example.com",
        help="Base URL for the application under test.",
    )


@pytest.fixture(scope="session")
def playwright_instance() -> Generator[Playwright, None, None]:
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright, pytestconfig: pytest.Config) -> Generator[Browser, None, None]:
    browser_name = pytestconfig.getoption("--browser")
    headed = pytestconfig.getoption("--headed")
    browser_type = getattr(playwright_instance, browser_name)
    browser = browser_type.launch(headless=not headed)
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def context(browser: Browser, pytestconfig: pytest.Config) -> Generator[BrowserContext, None, None]:
    base_url = pytestconfig.getoption("--base-url")
    context = browser.new_context(base_url=base_url)
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Generator[Page, None, None]:
    page = context.new_page()
    yield page
    page.close()


@pytest.fixture(scope="function")
def example_page(page: Page, pytestconfig: pytest.Config) -> ExamplePage:
    return ExamplePage(page=page, base_url=pytestconfig.getoption("--base-url"))


@pytest.fixture(scope="session")
def example_test_data() -> dict[str, str]:
    return {
        "heading": "Example Domain",
        "body_snippet": "illustrative examples",
        "more_info_url": "https://www.iana.org/domains/reserved",
    }
