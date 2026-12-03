import humanize


def test_clamp_callable_format():
    # docstring: clamp(1, format=intword, floor=1e6, floor_token="under ") -> 'under 1.0 million'
    assert humanize.clamp(1, format=humanize.intword, floor=1e6, floor_token="under ") == "under 1.0 million"
