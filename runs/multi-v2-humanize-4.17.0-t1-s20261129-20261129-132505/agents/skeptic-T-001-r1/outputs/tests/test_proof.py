import humanize


def test_docstring_examples():
    # docstring: naturalsize(3000000) -> '3.0 MB'
    assert humanize.naturalsize(3000000) == "3.0 MB"
    # docstring: naturalsize(3000, False, True) -> '2.9K'
    assert humanize.naturalsize(3000, False, True) == "2.9K"


def test_rounding_step_up():
    # source comment: 999999 steps up so the result reads "1.0 MB"
    assert humanize.naturalsize(999999) == "1.0 MB"
