"""Shared pytest fixtures for Playwright."""

from __future__ import annotations

from typing import Generator

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from amazon_framework.config.settings import Settings, get_settings
from amazon_framework.pages.login_page import LoginPage


@pytest.fixture(scope="session")
def settings() -> Settings:
    return get_settings()


@pytest.fixture(scope="session")
def playwright_instance() -> Generator[Playwright, None, None]:
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright, settings: Settings) -> Generator[Browser, None, None]:
    browser_factory = getattr(playwright_instance, settings.browser)
    browser = browser_factory.launch(headless=settings.headless, slow_mo=settings.slow_mo_ms)
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def context(browser: Browser, settings: Settings) -> Generator[BrowserContext, None, None]:
    context = browser.new_context(
        base_url=settings.base_url,
        viewport={"width": 1280, "height": 720},
        ignore_https_errors=False,
    )
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Generator[Page, None, None]:
    page = context.new_page()
    yield page
    page.close()


@pytest.fixture(scope="function")
def login_page(page: Page, settings: Settings) -> Generator[LoginPage, None, None]:
    login = LoginPage(page, settings)
    login.open_login()
    yield login
