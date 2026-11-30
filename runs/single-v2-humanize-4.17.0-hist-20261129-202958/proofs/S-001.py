import datetime as dt

from humanize import precisedelta


def test_precisedelta_minimum_unit_years_drops_smaller_units():
    # precisedelta docs: "minimum_unit ... If the delta is too small to be represented
    # with the minimum unit..." and quotient docstring: if unit is the minimum unit the
    # remainder is zero, nothing smaller than minimum_unit may be shown.
    delta = dt.timedelta(days=364, seconds=77760)  # 364.9 days
    assert precisedelta(delta, minimum_unit="years") == "1 year"
