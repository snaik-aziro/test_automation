"""Helper utilities for the Amazon login automation tests."""
from __future__ import annotations

import datetime as _dt
from typing import Any


def timestamp() -> str:
    """Return an ISO-8601 like timestamp safe for filenames."""
    return _dt.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")


def assert_contains(text: str, expected_substring: str) -> None:
    """Assert that `expected_substring` exists within `text` with a clear message."""
    if expected_substring not in text:
        raise AssertionError(
            f"Expected '{expected_substring}' to be present in '{text}', but it was missing."
        )


def mask_secret(secret: str | None) -> str:
    """Return a masked representation of the provided secret for logging."""
    if not secret:
        return "<empty>"
    if len(secret) <= 4:
        return "*" * len(secret)
    return f"{secret[:2]}***{secret[-2:]}"


def build_screenshot_name(test_name: str) -> str:
    """Create a deterministic screenshot filename for a failed test."""
    safe_name = test_name.replace("::", "_")
    return f"{safe_name}_{timestamp()}.png"


def require_env(value: str | None, name: str) -> str:
    """Ensure an environment-driven credential exists before using it."""
    if not value:
        raise RuntimeError(
            f"Environment variable {name} is required for this test but was not provided."
        )
    return value


def log(message: str, *, prefix: str = "[INFO]") -> None:
    """Lightweight logging helper for debugging test execution."""
    print(f"{prefix} {message}")
