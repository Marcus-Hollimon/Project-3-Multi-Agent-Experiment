import pytest
import humanize


def test_naturaldelta_unknown_minimum_unit_raises_valueerror():
    # map.json: "minimum_unit must be seconds/milliseconds/microseconds else ValueError"
    with pytest.raises(ValueError):
        humanize.naturaldelta(1, minimum_unit="foo")
