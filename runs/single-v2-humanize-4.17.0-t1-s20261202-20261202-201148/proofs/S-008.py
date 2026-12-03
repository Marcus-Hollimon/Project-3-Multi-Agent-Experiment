import humanize
from humanize import *
def test_x():
    # docstring: metric(1500, "V") -> "1.50 kV"
    assert humanize.metric(1500, "V") == "1.50 kV"
