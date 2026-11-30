import gettext
import humanize


def test_activate_none_means_no_translation():
    # docstring: "If None, defaults to no translation. Similar to calling deactivate()."
    t = humanize.i18n.activate(None)
    assert isinstance(t, gettext.NullTranslations)
    humanize.i18n.deactivate()
