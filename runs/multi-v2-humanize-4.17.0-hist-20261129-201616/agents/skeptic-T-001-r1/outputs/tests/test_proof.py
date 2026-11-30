import humanize


def test_fractional_carries_whole_part():
    # docstring: returns "a fraction, or a whole number, or a mixed fraction";
    # '2 1/1' is none of these; 2.9999 is ~3 -> whole number '3'.
    assert humanize.fractional(2.9999) == "3"


def test_fractional_no_one_over_one():
    # '1/1' is not a proper fraction; should be the whole number '1'.
    assert humanize.fractional(0.9999) == "1"
