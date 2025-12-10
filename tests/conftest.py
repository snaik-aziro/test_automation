from __future__ import annotations

from pathlib import Path
from typing import Generator

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, sync_playwright

from config.settings import Settings
from tests.pages.home_page import HomePage
from tests.pages.login_page import LoginPage


@pytest.fixture(scope="session")
def settings() -> Settings:
    return Settings()


@pytest.fixture(scope="session")
def artifacts_dir() -> Path:
    base = Path("artifacts")
    base.mkdir(parents=True, exist_ok=True)
    return base


@pytest.fixture(scope="session")
def playwright_instance() -> Generator:
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance, settings: Settings):
    browser_factory = getattr(playwright_instance, settings.browser_name)
    browser = browser_factory.launch(**settings.launch_options())
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def context(request: pytest.FixtureRequest, browser: Browser, settings: Settings, artifacts_dir: Path) -> Generator[BrowserContext, None, None]:
    context_options = settings.context_options()
    record_video_dir = context_options.pop("record_video_dir", None)
    if record_video_dir:
        video_dir = artifacts_dir / "video"
        video_dir.mkdir(parents=True, exist_ok=True)
        context_options["record_video_dir"] = str(video_dir)

    context = browser.new_context(**context_options)

    if settings.trace != "off":
        context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield context

    if settings.trace != "off":
        trace_path = artifacts_dir / f"trace-{request.node.name}.zip"
        context.tracing.stop(path=str(trace_path))

    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Generator[Page, None, None]:
    page = context.new_page()
    yield page
    page.close()


@pytest.fixture
def home_page(page: Page, settings: Settings) -> HomePage:
    return HomePage(page, settings)


@pytest.fixture
def login_page(home_page: HomePage) -> LoginPage:
    home_page.load()
    return home_page.go_to_login()
