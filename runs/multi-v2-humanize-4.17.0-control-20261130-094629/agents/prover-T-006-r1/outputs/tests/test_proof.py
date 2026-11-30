import datetime as dt
import humanize


def test_naturaltime_inf_returned_unchanged():
    # naturaltime shares naturaldelta's logic: non-convertible values (inf/nan)
    # are returned unchanged (as str), as naturaldelta's docstring says:
    # "In that case, a `value` is returned unchanged." naturaltime has code
    # `if date is None: return str(value)` for this case; it must not crash.
    now = dt.datetime(2020, 1, 1)
    assert humanize.naturaldelta(float("inf")) == "inf"
    assert humanize.naturaltime(float("inf"), when=now) == "inf"
