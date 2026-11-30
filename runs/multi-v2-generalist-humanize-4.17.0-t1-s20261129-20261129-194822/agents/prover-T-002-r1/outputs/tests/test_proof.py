import humanize


def test_naturalsize_decimal():
    # docstring: >>> naturalsize(3000000) -> '3.0 MB'
    assert humanize.naturalsize(3000000) == "3.0 MB"


def test_naturalsize_binary():
    # docstring: >>> naturalsize(3000, True) -> '2.9 KiB'
    assert humanize.naturalsize(3000, True) == "2.9 KiB"


def test_naturalsize_huge():
    # docstring: >>> naturalsize(10**34 * 3) -> '30000.0 QB'
    assert humanize.naturalsize(10**34 * 3) == "30000.0 QB"
