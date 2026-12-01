"""Pure time helpers (no Google calls) - easy to unit-test."""

import re
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

TZ_NAME = "Asia/Jerusalem"
TZ = ZoneInfo(TZ_NAME)
_RELATIVE = re.compile(r"^now\s*\+\s*(\d+)\s*([hm])$", re.IGNORECASE)


def now() -> datetime:
    return datetime.now(TZ).replace(second=0, microsecond=0)


def parse_when(value: str) -> datetime:
    """Accept ISO 'YYYY-MM-DDTHH:MM' (local time) or 'now+4h' / 'now+30m'."""
    value = value.strip()
    rel = _RELATIVE.match(value)
    if rel:
        amount, unit = int(rel.group(1)), rel.group(2).lower()
        return now() + (timedelta(hours=amount) if unit == "h" else timedelta(minutes=amount))
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return dt.replace(tzinfo=TZ) if dt.tzinfo is None else dt.astimezone(TZ)


def day_window(day: str, start: str, end: str) -> tuple[datetime, datetime]:
    d = date.fromisoformat(day)
    return (
        datetime.combine(d, time.fromisoformat(start), TZ),
        datetime.combine(d, time.fromisoformat(end), TZ),
    )


def free_slots(busy, window_start, window_end, minutes):
    """Return free (start, end) gaps of at least `minutes` inside the window.

    `busy` is a list of (start, end) datetimes, in any order, may overlap.
    """
    need = timedelta(minutes=minutes)
    cursor, gaps = window_start, []
    for b_start, b_end in sorted(busy):
        b_start = min(max(b_start, window_start), window_end)
        b_end = min(max(b_end, window_start), window_end)
        if b_end <= cursor:
            continue
        if b_start - cursor >= need:
            gaps.append((cursor, b_start))
        cursor = max(cursor, b_end)
    if window_end - cursor >= need:
        gaps.append((cursor, window_end))
    return gaps


def fmt(dt: datetime) -> str:
    return dt.astimezone(TZ).strftime("%Y-%m-%d %H:%M")
