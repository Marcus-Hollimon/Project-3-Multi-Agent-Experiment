import humanize


def test_naturaltime_inf_returned_unchanged():
    # naturaldelta docstring: values that cannot be converted to int ("cannot be float
    # due to 'inf' or 'nan'") are "returned unchanged". naturaltime shares this value
    # handling (nan -> 'nan' and naturaldelta(inf) -> 'inf' already work).
    assert humanize.naturaltime(float("inf")) == "inf"


def test_naturaltime_neg_inf_returned_unchanged():
    assert humanize.naturaltime(float("-inf")) == "-inf"
