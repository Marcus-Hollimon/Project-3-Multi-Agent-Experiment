import gettext
import humanize


def test_activate_none_is_like_deactivate():
    # docstring: "If None, defaults to no translation. Similar to calling deactivate()."
    try:
        t = humanize.activate(None)
        assert isinstance(t, gettext.NullTranslations)
        assert humanize.intword(1_000_000) == "1.0 million"
    finally:
        humanize.deactivate()
