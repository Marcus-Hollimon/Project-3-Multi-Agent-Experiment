import humanize
from humanize import *
def test_x():
    # docstring: fractional(0.3) -> "3/10"
    assert humanize.fractional(0.3) == "3/10"
