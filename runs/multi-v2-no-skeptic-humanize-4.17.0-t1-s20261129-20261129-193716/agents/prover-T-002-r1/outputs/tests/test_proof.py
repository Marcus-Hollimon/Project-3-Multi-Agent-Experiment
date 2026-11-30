import humanize

def test_naturalsize_mb():
    # docstring: naturalsize(3000000) -> '3.0 MB'
    assert humanize.naturalsize(3000000) == "3.0 MB"

def test_naturalsize_huge():
    # docstring: naturalsize(10**34 * 3) -> '30000.0 QB'
    assert humanize.naturalsize(10**34 * 3) == "30000.0 QB"
