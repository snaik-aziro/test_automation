"""
Example pytest test that exercises the ExamplePage object.
"""

from __future__ import annotations

from pages.example_page import ExamplePage


def test_example_domain_navigation(example_page: ExamplePage, example_test_data: dict[str, str]) -> None:
    """
    Validate that we can load the Example Domain landing page and follow the link.
    """
    example_page.load()

    assert example_page.heading_text() == example_test_data["heading"]
    assert example_test_data["body_snippet"] in example_page.body_copy()

    example_page.go_to_more_information()
    example_page.wait_for_url(example_test_data["more_info_url"])
