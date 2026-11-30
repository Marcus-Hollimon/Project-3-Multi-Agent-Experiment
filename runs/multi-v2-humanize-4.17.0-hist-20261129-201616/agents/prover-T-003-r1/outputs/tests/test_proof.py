import humanize


def test_precisedelta_inf_returned_unchanged():
    # naturaldelta docstring: "cannot be float due to 'inf' or 'nan'. In that case,
    # a `value` is returned unchanged." precisedelta shares this handling (it
    # returns str(value) for nan / non-numeric); inf should not crash.
    assert humanize.precisedelta(float("nan")) == "nan"
    assert humanize.precisedelta(float("inf")) == "inf"
    assert humanize.precisedelta(float("-inf")) == "-inf"
