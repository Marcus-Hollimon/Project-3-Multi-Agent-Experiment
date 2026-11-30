import humanize


def test_naturaltime_inf_returned_unchanged():
    # naturaldelta docstring: values that cannot be converted to int
    # ("cannot be float due to inf or nan") are "returned unchanged".
    # naturaltime is built on the same conversion and handles nan this way.
    assert humanize.naturaldelta(float("inf")) == "inf"
    assert humanize.naturaltime(float("nan")) == "nan"
    assert humanize.naturaltime(float("inf")) == "inf"
