"""Read and atomically write a JSON file holding a list of object rows.

Shared by the admin-managed stores (custom providers, combos). Reads tolerate a
missing or corrupt file; writes go through a temp file and ``os.replace`` so a
crash never leaves a half-written store.
"""

import json
import os
from pathlib import Path
from typing import Any


def read_json_records(path: Path) -> list[dict[str, Any]]:
    """Read raw JSON rows, tolerating a missing or corrupt store."""
    if not path.is_file():
        return []
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except OSError, ValueError:
        return []
    if isinstance(payload, list):
        return [entry for entry in payload if isinstance(entry, dict)]
    return []


def write_json_records(path: Path, records: list[dict[str, Any]]) -> None:
    """Atomically persist JSON rows (tmp file + os.replace)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = path.with_suffix(path.suffix + ".tmp")
    try:
        temp_path.write_text(
            json.dumps(records, indent=2) + "\n",
            encoding="utf-8",
        )
        os.replace(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)
