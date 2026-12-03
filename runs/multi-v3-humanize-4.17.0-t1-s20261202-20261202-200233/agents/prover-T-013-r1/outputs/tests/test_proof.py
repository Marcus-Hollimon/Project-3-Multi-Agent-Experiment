from humanize.time import _quotient_and_remainder, Unit


def test_quotient_rounding_returns_value():
    # docstring: _quotient_and_remainder(36, 24, Unit.DAYS, Unit.DAYS, [], "%0.2f") -> (1.5, 0)
    assert _quotient_and_remainder(36, 24, Unit.DAYS, Unit.DAYS, [], "%0.2f") == (1.5, 0)
