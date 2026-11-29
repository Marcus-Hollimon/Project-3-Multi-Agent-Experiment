import humanize


def test_naturalsize_basic():
    # docstring: naturalsize(3000000) -> '3.0 MB'
    assert humanize.naturalsize(3000000) == "3.0 MB"


def test_naturalsize_gnu_binary():
    # docstring: naturalsize(3000, False, True) -> '2.9K'
    assert humanize.naturalsize(3000, False, True) == "2.9K"


def test_naturalsize_rounding_carry():
    # rounding 999.999 kB carries to '1.0 MB'
    assert humanize.naturalsize(999999) == "1.0 MB"


def test_naturalsize_huge():
    # docstring: naturalsize(10**34 * 3) -> '30000.0 QB'
    assert humanize.naturalsize(10**34 * 3) == "30000.0 QB"
