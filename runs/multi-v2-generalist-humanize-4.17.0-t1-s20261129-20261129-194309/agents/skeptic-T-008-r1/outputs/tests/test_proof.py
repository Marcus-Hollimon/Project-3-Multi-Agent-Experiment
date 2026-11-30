import humanize


def test_naturalsize_quettabytes():
    # docstring: naturalsize(10**34 * 3) -> '30000.0 QB'
    assert humanize.naturalsize(10**34 * 3) == "30000.0 QB"
