import humanize


def test_mb():
    # docstring: naturalsize(3000000) -> '3.0 MB' (via 10**34*3 -> '30000.0 QB' too)
    assert humanize.naturalsize(3000000) == "3.0 MB"


def test_carry():
    # rounding carry: 999999 should step up to '1.0 MB' per code comment
    assert humanize.naturalsize(999999) == "1.0 MB"


def test_huge():
    # docstring: naturalsize(10**34 * 3) -> '30000.0 QB'
    assert humanize.naturalsize(10**34 * 3) == "30000.0 QB"
