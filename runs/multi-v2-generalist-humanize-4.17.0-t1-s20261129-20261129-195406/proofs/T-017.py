import datetime as dt
import humanize.time as ht


def test_sixty_seconds_promoted_to_minute(monkeypatch):
    # Work around the separate, unrelated crash in _suppress_lower_units (returns `unit`
    # instead of the set) so only the `secs > 60` promotion check is exercised.
    def fixed(min_unit, suppress):
        suppress = set(suppress)
        for unit in ht.Unit:
            if unit == min_unit:
                break
            suppress.add(unit)
        return suppress

    def fixed_round(format, value):
        # Same, but returning the numeric value as the docstring says (the real one
        # returns the string; another unrelated bug).
        result = format % value
        try:
            return int(result)
        except ValueError:
            return float(result)

    monkeypatch.setattr(ht, "_suppress_lower_units", fixed)
    monkeypatch.setattr(ht, "_rounding_by_fmt", fixed_round)
    # Source comment: "Due to rounding, it could be that a unit is high enough to be
    # promoted to a higher unit ... 59.9 minutes was rounded to 60 minutes, and thus it
    # should become 0 minutes and one hour more." Same applies to 59.999s -> 60s -> 1 minute.
    out = ht.precisedelta(dt.timedelta(seconds=59.9999))
    assert out == "1 minute"
