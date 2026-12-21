"""UTC stamps for bench entries."""

from datetime import datetime, timezone


def simdi() -> datetime:
    return datetime.now(timezone.utc)


def damga(dt: datetime | None = None) -> str:
    value = simdi() if dt is None else dt
    return value.strftime("%Y-%m-%dT%H:%M:%SZ")
