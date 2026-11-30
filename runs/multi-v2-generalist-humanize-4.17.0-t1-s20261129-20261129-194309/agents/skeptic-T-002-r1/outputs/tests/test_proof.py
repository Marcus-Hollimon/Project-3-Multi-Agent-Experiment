import humanize


def test_naturalsize_decimal():
    # docstring: >>> naturalsize(3000000) -> '3.0 MB'
    assert humanize.naturalsize(3000000) == "3.0 MB"


def test_naturalsize_gnu():
    # docstring: >>> naturalsize(3000, False, True) -> '2.9K'
    assert humanize.naturalsize(3000, False, True) == "2.9K"
