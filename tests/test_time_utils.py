"""Offline unit tests for the time logic (no Google account needed).

Run:  uv run pytest -q
"""

import sys
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from time_utils import TZ, day_window, free_slots, now, parse_when  # noqa: E402


def test_parse_iso_is_local_time():
    dt = parse_when("2026-12-01T18:30")
    assert dt.tzinfo == TZ and dt.hour == 18 and dt.minute == 30


def test_parse_relative_four_hours():
    diff = parse_when("now+4h") - now()
    assert timedelta(hours=3, minutes=59) <= diff <= timedelta(hours=4, minutes=1)


def test_free_slots_between_meetings():
    ws, we = day_window("2026-12-01", "09:00", "17:00")
    busy = [(ws, ws + timedelta(minutes=90)),                          # 09:00-10:30
            (ws + timedelta(hours=4), ws + timedelta(hours=5))]        # 13:00-14:00
    gaps = free_slots(busy, ws, we, 60)
    assert [(a.hour, a.minute, b.hour) for a, b in gaps] == [(10, 30, 13), (14, 0, 17)]


def test_free_slots_overlapping_and_outside_window():
    ws, we = day_window("2026-12-01", "09:00", "17:00")
    busy = [(ws - timedelta(hours=2), ws + timedelta(hours=1)),        # 07:00-10:00
            (ws + timedelta(minutes=30), ws + timedelta(hours=2)),      # 09:30-11:00
            (we + timedelta(hours=1), we + timedelta(hours=2))]         # after window
    gaps = free_slots(busy, ws, we, 60)
    assert [(a.hour, b.hour) for a, b in gaps] == [(11, 17)]


def test_no_slot_when_day_is_full():
    ws, we = day_window("2026-12-01", "09:00", "17:00")
    assert free_slots([(ws, we)], ws, we, 30) == []
