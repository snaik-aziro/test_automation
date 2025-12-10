"""Pytest fixtures configuring a headed Playwright browser session."""
from __future__ import annotations

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, sync_playwright

from amazon_ui_automation.config import settings
from amazon_ui_automation.pages.login_page import LoginPage


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--headless",
        action="store_true",
        default=settings.headless,
        help="Run the Playwright browser without a UI",
    )
    parser.addoption(
        "--slowmo",
        action="store",
        type=int,
        default=settings.slow_mo,
        help="Delay (ms) after each Playwright action",
    )


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance, request) -> Browser:
    headless = bool(request.config.getoption("--headless"))
    slow_mo = int(request.config.getoption("--slowmo"))
    browser = playwright_instance.chromium.launch(
        headless=headless,
        slow_mo=slow_mo,
        args=["--start-maximized"],
    )
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def context(browser: Browser) -> BrowserContext:
    context = browser.new_context(viewport={"width": 1280, "height": 780})
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Page:
    page = context.new_page()
    yield page
    page.close()


@pytest.fixture(scope="function")
def login_page(page: Page) -> LoginPage:
    login = LoginPage(page)
    login.load()
    return login
