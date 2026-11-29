import pytest
from humanize.time import Unit


def test_unit_lt_non_unit_raises():
    # Python data model: rich comparison must return NotImplemented for unsupported
    # types, so `Unit.HOURS < 5` raises TypeError (functools.total_ordering relies on it).
    with pytest.raises(TypeError):
        Unit.HOURS < 5
