"""
Shared Playwright helpers for all page objects.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from playwright.sync_api import Locator, Page, expect


@dataclass
class BasePage:
    """
    Base wrapper around Playwright's Page with convenience helpers.
    """

    page: Page
    base_url: str | None = None
    default_timeout: int = 10_000

    def __post_init__(self) -> None:
        if self.base_url:
            self.base_url = self.base_url.rstrip("/")
        self.page.set_default_timeout(self.default_timeout)

    # ------------------------------------------------------------------ #
    # Navigation helpers
    # ------------------------------------------------------------------ #
    def goto(self, *, url: str | None = None, path: str | None = None, **goto_kwargs: Any) -> None:
        """
        Navigate to an absolute URL or to a path relative to base_url.
        """
        target_url = self._resolve_target_url(url=url, path=path)
        self.page.goto(target_url, **goto_kwargs)

    def refresh(self) -> None:
        """Reload the current page."""
        self.page.reload()

    def wait_for_url(self, expected: str, timeout: int | None = None) -> None:
        """
        Wait for the page URL to fully match an expected value.
        """
        expect(self.page).to_have_url(expected, timeout=timeout or self.default_timeout)

    # ------------------------------------------------------------------ #
    # Element interaction helpers
    # ------------------------------------------------------------------ #
    def locator(self, selector: str) -> Locator:
        """
        Retrieve a Locator for re-use in child page objects.
        """
        return self.page.locator(selector)

    def wait_for_element(self, selector: str, state: str = "visible", timeout: int | None = None) -> Locator:
        locator = self.locator(selector)
        locator.wait_for(state=state, timeout=timeout or self.default_timeout)
        return locator

    def click(self, selector: str, timeout: int | None = None, **kwargs: Any) -> None:
        self.wait_for_element(selector, timeout=timeout)
        self.locator(selector).click(timeout=timeout or self.default_timeout, **kwargs)

    def type_text(self, selector: str, text: str, clear: bool = True, timeout: int | None = None) -> None:
        self.wait_for_element(selector, timeout=timeout)
        locator = self.locator(selector)
        if clear:
            locator.fill(text, timeout=timeout or self.default_timeout)
        else:
            locator.type(text, timeout=timeout or self.default_timeout)

    def get_text(self, selector: str, timeout: int | None = None) -> str:
        locator = self.wait_for_element(selector, timeout=timeout)
        return locator.inner_text(timeout=timeout or self.default_timeout).strip()

    def is_visible(self, selector: str, timeout: int | None = None) -> bool:
        locator = self.locator(selector)
        try:
            locator.wait_for(state="visible", timeout=timeout or self.default_timeout)
            return True
        except Exception:
            return False

    def screenshot(self, *, path: str, full_page: bool = False) -> None:
        self.page.screenshot(path=path, full_page=full_page)

    # ------------------------------------------------------------------ #
    # Internal helpers
    # ------------------------------------------------------------------ #
    def _resolve_target_url(self, *, url: str | None, path: str | None) -> str:
        """
        Decide which URL to navigate to based on provided arguments.
        """
        if url:
            return url

        if self.base_url and path:
            return f"{self.base_url}/{path.lstrip('/')}"

        if self.base_url and not path:
            return self.base_url

        if path and path.startswith("http"):
            return path

        raise ValueError("Provide either url or path with a configured base_url.")
