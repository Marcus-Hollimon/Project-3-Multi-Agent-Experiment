import datetime as dt

import pytest

import humanize
import humanize.time as ht


@pytest.fixture(autouse=True)
def _work_around_unrelated_crash(monkeypatch):
    # Separate bug: _suppress_lower_units returns `unit` instead of the set, which
    # crashes every precisedelta call. Patch it to isolate the secs > 60 check.
    def fixed(min_unit, suppress):
        suppress = set(suppress)
        for unit in ht.Unit:
            if unit == min_unit:
                break
            suppress.add(unit)
        return suppress

    monkeypatch.setattr(ht, "_suppress_lower_units", fixed)

    # Another separate bug: _rounding_by_fmt returns the string, not the number.
    def rounding(format, value):
        result = format % value
        try:
            return int(result)
        except ValueError:
            return float(result)

    monkeypatch.setattr(ht, "_rounding_by_fmt", rounding)


def test_rounded_seconds_promoted_to_minute():
    # Source comment: "Due to rounding, it could be that a unit is high enough to be
    # promoted to a higher unit." 59.9999s with '%0.0f' rounds to 60 seconds => 1 minute.
    assert humanize.precisedelta(dt.timedelta(seconds=59.9999), format="%0.0f") == "1 minute"


def test_exactly_60_seconds_is_one_minute():
    # Same rule: 60 seconds must be promoted to 1 minute, as 60 minutes -> 1 hour (>= 60).
    assert humanize.precisedelta(dt.timedelta(minutes=59, seconds=59.9999), format="%0.0f") == "1 hour"
