from humanize import ordinal
def test_x():
    # +inf should be reported as +Inf (inf vs -inf distinguishable)
    assert ordinal(float("inf")) == "+Inf"
