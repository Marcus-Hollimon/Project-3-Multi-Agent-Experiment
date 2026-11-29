import humanize


def test_precisedelta_inf_returns_str():
    # time.py _date_and_delta docstring: "If that's not possible, return (None, value)";
    # precisedelta then returns str(value) when date is None.
    # naturaldelta(inf) already returns 'inf' for the same unconvertible input.
    assert humanize.precisedelta(float("inf")) == "inf"
