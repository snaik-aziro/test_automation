"""
Example Page Object demonstrating BasePage usage.
"""

from __future__ import annotations

from .base_page import BasePage


class ExamplePage(BasePage):
    """
    Page object for https://example.com/.
    """

    URL = "https://example.com/"
    MAIN_HEADING = "h1"
    PARAGRAPH = "p"
    MORE_INFORMATION = "a:has-text('More information')"

    def load(self) -> None:
        """Navigate to the Example Domain home page."""
        self.goto(url=self.URL)
        self.wait_for_element(self.MAIN_HEADING)

    def heading_text(self) -> str:
        """Return the text of the main heading."""
        return self.get_text(self.MAIN_HEADING)

    def body_copy(self) -> str:
        """Return the body paragraph text."""
        return self.get_text(self.PARAGRAPH)

    def go_to_more_information(self) -> None:
        """Visit the external IANA page linked from the site."""
        self.click(self.MORE_INFORMATION)
