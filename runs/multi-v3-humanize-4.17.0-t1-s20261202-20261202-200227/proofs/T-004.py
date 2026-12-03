from humanize import clamp, intword


def test_clamp_callable_format():
    # clamp docstring: clamp(1, format=intword, floor=1e6, floor_token="under ") -> 'under 1.0 million'
    assert clamp(1, format=intword, floor=1e6, floor_token="under ") == "under 1.0 million"
