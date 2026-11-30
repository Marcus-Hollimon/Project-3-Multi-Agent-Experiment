import humanize


def test_intword_just_below_decillion_rounds_up_to_next_unit():
    # Docstring: 1_000_000 -> "1.0 million"; values rounding to the next power
    # should be shown as 1.0 of the next unit, not "1000.0" of the lower one.
    # 10**33-1 rounds to 1.0 decillion (supported up to decillion).
    assert humanize.intword(10**33 - 1) == "1.0 decillion"
