"""Scheduling primitives for mesaflow pipelines."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Schedule:
    """A cron-like schedule expressed as comma-separated field values."""

    minute: str = "*"
    hour: str = "*"


def due_now(schedule: Schedule, hour: int, minute: int) -> bool:
    """Return True when the schedule matches the supplied clock values."""
    return _field_matches(schedule.hour, hour) and _field_matches(schedule.minute, minute)


def _field_matches(expr: str, value: int) -> bool:
    if expr == "*":
        return True
    return any(int(part) == value for part in expr.split(",") if part.strip())
