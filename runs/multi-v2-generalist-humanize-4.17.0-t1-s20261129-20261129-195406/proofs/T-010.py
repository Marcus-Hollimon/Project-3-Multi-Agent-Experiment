import humanize
from humanize import i18n


def test_activate_none_is_no_translation():
    # docstring: "If None, defaults to no translation. Similar to calling deactivate()."
    humanize.deactivate()
    try:
        i18n.activate(None)
    finally:
        humanize.deactivate()
    assert humanize.intword(1_000_000) == "1.0 million"
