import humanize
from humanize import *
def test_x():
    # nan/inf handling: +Inf documented via _format_not_finite semantic
    assert humanize.intword(float("inf")) == "+Inf"
