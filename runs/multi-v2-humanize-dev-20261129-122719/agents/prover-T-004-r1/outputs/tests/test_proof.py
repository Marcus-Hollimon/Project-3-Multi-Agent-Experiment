import humanize


# naturaldelta docstring: values that cannot be converted ("'inf' or 'nan'") are
# returned unchanged. naturaltime/precisedelta use the same "return value unchanged
# if not convertible" path (_date_and_delta), and already do so for nan; inf should
# behave the same rather than raising OverflowError.
def test_naturaltime_inf_returned_unchanged():
    assert humanize.naturaltime(float("inf")) == "inf"


def test_precisedelta_inf_returned_unchanged():
    assert humanize.precisedelta(float("inf")) == "inf"
