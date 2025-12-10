"""Simple logging helper shared across the framework."""

from __future__ import annotations

import logging
import os

_LOG_FORMAT = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
_LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()


def get_logger(name: str) -> logging.Logger:
    """Return a module level logger configured once."""
    if not logging.getLogger().handlers:
        logging.basicConfig(level=_LOG_LEVEL, format=_LOG_FORMAT)
    return logging.getLogger(name)
