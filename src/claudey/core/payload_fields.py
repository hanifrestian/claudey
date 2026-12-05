"""Shape checks for loosely typed upstream payloads.

Provider responses arrive as dicts or as SDK objects, and their fields are not
schema-stable, so parsers read them through these small, defensive helpers.
"""

from collections.abc import Mapping, Sequence
from typing import Any


def payload_field(item: Any, name: str) -> Any:
    """Return ``name`` from a mapping key or an object attribute, else None."""
    if isinstance(item, Mapping):
        return item.get(name)
    return getattr(item, name, None)


def is_sequence(value: Any) -> bool:
    """Return whether ``value`` is a list-like sequence (not text or bytes)."""
    return isinstance(value, Sequence) and not isinstance(
        value, str | bytes | bytearray
    )


def string_or_none(value: Any) -> str | None:
    """Return ``value`` when it is a string, else None."""
    return value if isinstance(value, str) else None
