import datetime as dt
import humanize


def test_naturaltime_inf_returned_as_string():
    # naturaltime falls back to str(value) when _date_and_delta can't convert (date None);
    # naturaldelta docs: non-convertible values such as 'inf'/'nan' are returned unchanged.
    now = dt.datetime(2020, 1, 1)
    assert humanize.naturaldelta(float("inf")) == "inf"
    assert humanize.naturaltime(float("inf"), when=now) == "inf"


def test_naturaltime_neg_inf():
    assert humanize.naturaltime(float("-inf"), when=dt.datetime(2020, 1, 1)) == "-inf"
