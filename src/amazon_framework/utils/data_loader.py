"""Helpers for retrieving test data files."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Optional

from amazon_framework.config.settings import get_settings


class JsonDataLoader:
    """Loads JSON fixtures relative to the project's data directory."""

    def __init__(self, base_dir: Optional[Path] = None) -> None:
        settings = get_settings()
        self.base_dir = base_dir or settings.data_dir

    def load(self, relative_path: str) -> Any:
        file_path = Path(self.base_dir) / relative_path
        if not file_path.exists():
            raise FileNotFoundError(f"JSON fixture not found: {file_path}")
        with file_path.open(encoding="utf-8") as handle:
            return json.load(handle)
