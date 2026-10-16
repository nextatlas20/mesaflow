"""Windowing helpers for streaming aggregation."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Window:
    """A half-open aggregation window in milliseconds."""

    start_ms: int
    end_ms: int


def tumbling_windows(start_ms: int, end_ms: int, size_ms: int):
    """Yield half-open tumbling windows covering [start_ms, end_ms)."""
    if size_ms <= 0:
        raise ValueError("size_ms must be positive")
    cursor = start_ms
    while cursor < end_ms:
        yield Window(cursor, min(cursor + size_ms, end_ms))
        cursor += size_ms
