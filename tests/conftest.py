import pytest
from playwright.sync_api import BrowserContext, Page, sync_playwright

from amazon_automation.config.settings import Settings, get_settings
from amazon_automation.pages.home_page import HomePage
from amazon_automation.pages.login_page import LoginPage
from amazon_automation.utils.logger import get_logger


@pytest.fixture(scope="session")
def settings() -> Settings:
    return get_settings()


@pytest.fixture(scope="session")
def logger():
    return get_logger("tests")


@pytest.fixture(scope="session")
def browser_context(settings: Settings) -> BrowserContext:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=settings.headless, slow_mo=settings.slow_mo_ms)
        context = browser.new_context(
            viewport={"width": settings.viewport_width, "height": settings.viewport_height},
            base_url=settings.base_url,
        )
        yield context
        context.close()
        browser.close()


@pytest.fixture
def page(browser_context: BrowserContext) -> Page:
    page = browser_context.new_page()
    yield page
    page.close()


@pytest.fixture
def home_page(page: Page, settings: Settings) -> HomePage:
    return HomePage(page, settings)


@pytest.fixture
def login_page(page: Page, settings: Settings) -> LoginPage:
    return LoginPage(page, settings)

