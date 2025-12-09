"""Base page object with shared browser interactions."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Optional

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError

from config.config import config
from utils.helpers import build_screenshot_name, log


class BasePage:
    """Base class providing convenience methods for Playwright pages."""

    def __init__(self, page: Page, name: str = "BasePage") -> None:
        self.page = page
        self.name = name
        self.timeout = config.timeout

    def wait_for_element(self, locator: str, *, timeout: Optional[int] = None) -> None:
        """Wait for the element matching `locator` to be visible."""
        try:
            self.page.wait_for_selector(locator, timeout=timeout or self.timeout, state="visible")
        except PlaywrightTimeoutError as exc:
            raise AssertionError(f"Element '{locator}' was not visible after waiting") from exc

    def click(self, locator: str, *, timeout: Optional[int] = None) -> None:
        """Click the element safely after waiting for it to be actionable."""
        log(f"{self.name}: clicking {locator}")
        self.wait_for_element(locator, timeout=timeout)
        self.page.locator(locator).click(timeout=timeout or self.timeout)

    def type_text(self, locator: str, value: str, *, timeout: Optional[int] = None, clear: bool = True) -> None:
        """Type text into an input, optionally clearing it first."""
        log(f"{self.name}: typing into {locator}")
        self.wait_for_element(locator, timeout=timeout)
        field = self.page.locator(locator)
        if clear:
            field.fill("", timeout=timeout or self.timeout)
        field.type(value, timeout=timeout or self.timeout)

    def get_text(self, locator: str, *, timeout: Optional[int] = None) -> str:
        """Get the inner text of a specific element."""
        self.wait_for_element(locator, timeout=timeout)
        return self.page.locator(locator).inner_text(timeout=timeout or self.timeout)

    def is_visible(self, locator: str, *, timeout: Optional[int] = None) -> bool:
        """Return True if the element becomes visible within the timeout."""
        try:
            self.page.wait_for_selector(locator, state="visible", timeout=timeout or self.timeout)
            return True
        except PlaywrightTimeoutError:
            return False

    def take_screenshot(self, test_name: str) -> Path:
        """Capture a screenshot for debugging and return its path."""
        filename = build_screenshot_name(test_name)
        path = config.screenshot_dir / filename
        log(f"{self.name}: capturing screenshot {path}")
        self.page.screenshot(path=str(path), full_page=True)
        return path

    def navigate(self, url: str) -> None:
        """Navigate to the provided url with logging."""
        log(f"{self.name}: navigating to {url}")
        self.page.goto(url, timeout=self.timeout, wait_until="domcontentloaded")

    def wait_for_url_contains(self, text: str, *, timeout: Optional[int] = None) -> None:
        try:
            self.page.wait_for_url(lambda url: text in url, timeout=timeout or self.timeout)
        except PlaywrightTimeoutError as exc:
            raise AssertionError(f"URL did not contain '{text}' within timeout") from exc
