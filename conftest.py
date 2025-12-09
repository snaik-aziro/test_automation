"""Pytest fixtures powering the Amazon login automation suite."""
from __future__ import annotations

from pathlib import Path
from typing import Generator

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, sync_playwright

from config.config import config
from utils import helpers


@pytest.fixture(scope="session")
def playwright_instance():
    """Provide a shared Playwright driver for the test session."""
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance) -> Generator[Browser, None, None]:
    """Launch the configured browser once per test session."""
    browser_type = getattr(playwright_instance, config.browser_name)
    browser = browser_type.launch(headless=not config.headed, slow_mo=config.slow_mo)
    helpers.log(f"Launching {config.browser_name} | headed={config.headed}")
    yield browser
    helpers.log("Closing browser")
    browser.close()


@pytest.fixture(scope="function")
def context(browser: Browser) -> Generator[BrowserContext, None, None]:
    """Create an isolated browser context for each test."""
    context = browser.new_context(base_url=config.base_url, viewport={"width": 1920, "height": 1080})
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Generator[Page, None, None]:
    page = context.new_page()
    page.set_default_timeout(config.timeout)
    yield page
    page.close()


@pytest.fixture(autouse=True)
def capture_failure(request, page: Page):  # type: ignore[override]
    """Capture a screenshot automatically when a test fails."""
    yield
    rep = getattr(request.node, "rep_call", None)
    if rep and rep.failed:
        filename = helpers.build_screenshot_name(request.node.nodeid)
        path = config.screenshot_dir / filename
        page.screenshot(path=str(path), full_page=True)
        helpers.log(f"Screenshot captured: {path}", prefix="[ERROR]")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):  # type: ignore[override]
    """Expose test reports to fixtures (used for failure screenshots)."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


@pytest.fixture(scope="session")
def valid_email() -> str:
    return helpers.require_env(config.amazon_email, "AMAZON_EMAIL")


@pytest.fixture(scope="session")
def valid_password() -> str:
    return helpers.require_env(config.amazon_password, "AMAZON_PASSWORD")


@pytest.fixture(scope="session")
def invalid_email() -> str:
    return config.amazon_invalid_email


@pytest.fixture(scope="session")
def invalid_password() -> str:
    return config.amazon_invalid_password
