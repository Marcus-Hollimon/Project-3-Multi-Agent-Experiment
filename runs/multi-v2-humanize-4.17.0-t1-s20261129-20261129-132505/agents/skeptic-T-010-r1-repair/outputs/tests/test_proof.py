import gettext
import humanize


def test_activate_none_is_no_translation():
    # docstring: "If None, defaults to no translation. Similar to calling deactivate()."
    t = humanize.i18n.activate(None)
    assert isinstance(t, gettext.NullTranslations)
    assert humanize.naturalsize(1000) == "1.0 kB"
