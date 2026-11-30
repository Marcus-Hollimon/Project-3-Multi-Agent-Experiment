import humanize


def test_naturalsize_docstring_examples():
    # docstring: naturalsize(3000000) -> '3.0 MB'; (3000, True) -> '2.9 KiB'; (3000, False, True) -> '2.9K'
    assert humanize.naturalsize(3000000) == "3.0 MB"
    assert humanize.naturalsize(3000, True) == "2.9 KiB"
    assert humanize.naturalsize(3000, False, True) == "2.9K"


def test_naturalsize_huge():
    # docstring: naturalsize(10**34 * 3) -> '30000.0 QB'
    assert humanize.naturalsize(10**34 * 3) == "30000.0 QB"
