import pytest
from humanize.time import Unit


def test_unit_compare_with_int_raises_typeerror():
    # Python data model / functools.total_ordering: __lt__ must return
    # NotImplemented for unsupported types, so `Unit.DAYS < 5` raises TypeError.
    with pytest.raises(TypeError):
        Unit.DAYS < 5
    with pytest.raises(TypeError):
        Unit.DAYS >= "x"
