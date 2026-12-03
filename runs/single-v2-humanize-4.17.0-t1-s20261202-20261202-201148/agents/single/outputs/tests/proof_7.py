import humanize
from humanize import *
def test_x():
    # docstring: clamp(1, format=intword, floor=1e6, floor_token="under ") -> "under 1.0 million"
    assert humanize.clamp(1, format=humanize.intword, floor=1e6, floor_token="under ") == "under 1.0 million"
