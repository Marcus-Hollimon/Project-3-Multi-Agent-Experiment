import humanize


def test_naturaldelta_inf_baseline():
    # naturaldelta docstring: values that cannot be converted ('inf' or 'nan')
    # are returned unchanged (as str(value), the non-convertible path).
    assert humanize.naturaldelta(float("inf")) == "inf"


def test_naturaltime_inf():
    # Same non-convertible-value handling is implemented by the shared helper
    # _date_and_delta (returns (None, value)); naturaltime returns str(value) then.
    assert humanize.naturaltime(float("inf")) == "inf"


def test_precisedelta_inf():
    assert humanize.precisedelta(float("inf")) == "inf"
