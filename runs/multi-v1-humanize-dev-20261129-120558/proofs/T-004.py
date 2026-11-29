import humanize


def test_naturaltime_inf_returned_unchanged_like_nan():
    # naturaldelta docstring: non-int-convertible values ('inf' or 'nan') are
    # "returned unchanged"; naturaltime(nan) and naturaldelta(inf) already do.
    assert humanize.naturaldelta(float("inf")) == "inf"
    assert humanize.naturaltime(float("nan")) == "nan"
    assert humanize.naturaltime(float("inf")) == "inf"
