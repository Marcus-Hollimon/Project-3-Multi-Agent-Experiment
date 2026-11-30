import datetime as dt

import pytest

import humanize
import humanize.time as htime


@pytest.fixture(autouse=True)
def _isolate_unrelated_crash(monkeypatch):
    # _suppress_lower_units has a separate bug (returns `unit` instead of the set),
    # which makes every precisedelta call crash. Patch it so only the carry check is tested.
    def fixed(min_unit, suppress):
        suppress = set(suppress)
        for unit in htime.Unit:
            if unit == min_unit:
                break
            suppress.add(unit)
        return suppress

    monkeypatch.setattr(htime, "_suppress_lower_units", fixed)

    # _rounding_by_fmt also returns the string instead of the number; patch likewise.
    def rounding(format, value):
        result = format % value
        try:
            return int(result)
        except ValueError:
            return float(result)

    monkeypatch.setattr(htime, "_rounding_by_fmt", rounding)


def test_60_seconds_after_rounding_is_promoted_to_minute():
    # Source comment: "Due to rounding, it could be that a unit is high enough to be
    # promoted to a higher unit. Example: 59.9 minutes was rounded to 60 minutes, and
    # thus it should become 0 minutes and one hour more."  Same rule for seconds->minute
    # (60 seconds == 1 minute), as for minutes >= 60 and hours >= 24.
    result = humanize.precisedelta(
        dt.timedelta(seconds=59.9), minimum_unit="seconds", format="%.0f"
    )
    assert result == "1 minute"
