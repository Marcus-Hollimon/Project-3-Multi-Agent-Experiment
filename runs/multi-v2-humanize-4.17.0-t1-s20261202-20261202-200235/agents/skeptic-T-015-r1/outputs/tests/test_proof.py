import humanize


# _format_not_finite docstring: "handle infinite and nan cases"; its code defines
# '+Inf' for positive infinity and '-Inf' for negative infinity. Implied: sign must match.
def test_pos_inf():
    assert humanize.intword(float("inf")) == "+Inf"


def test_neg_inf():
    assert humanize.apnumber(float("-inf")) == "-Inf"
