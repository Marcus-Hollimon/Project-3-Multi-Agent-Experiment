import datetime as dt
import humanize

NOW = dt.datetime(2024, 1, 1, 12, 0, 0)

# _date_and_delta docstring: "If that's not possible, return (None, value)" and
# naturaldelta docs: non-convertible values (float inf/nan) are "returned unchanged".
# naturaldelta(inf) already returns inf; naturaltime shares the same helper and
# should degrade the same way instead of raising OverflowError.
def test_naturaldelta_inf_baseline():
    assert humanize.naturaldelta(float("inf")) == "inf"


def test_naturaltime_inf_returned_unchanged():
    assert humanize.naturaltime(float("inf"), when=NOW) == "inf"


def test_precisedelta_inf_returned_unchanged():
    assert humanize.precisedelta(float("inf")) == "inf"
