import datetime as dt
import humanize


def test_naturaltime_inf_returned_unchanged():
    # naturaldelta docstring: values that cannot be converted to int (inf/nan)
    # "a value is returned unchanged"; naturaltime shares _date_and_delta and
    # treats unconvertible values via str(value) (nan already works).
    now = dt.datetime(2020, 1, 1)
    assert humanize.naturaldelta(float("inf")) == "inf"
    assert humanize.naturaltime(float("nan"), when=now) == "nan"
    assert humanize.naturaltime(float("inf"), when=now) == "inf"
