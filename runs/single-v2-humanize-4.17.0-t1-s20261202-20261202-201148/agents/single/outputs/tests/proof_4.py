import humanize
from humanize import *
def test_x():
    # docstring: intcomma("1000") -> "1,000"
    assert humanize.intcomma("1000") == "1,000"
