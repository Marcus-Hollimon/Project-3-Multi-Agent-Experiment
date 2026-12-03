import gettext
import humanize


def test_activate_new_locale_returns_translation():
    # activate docstring: "Returns: gettext.NullTranslations: Translation object
    # for the selected locale."
    try:
        t = humanize.i18n.activate("fr_FR")
        assert isinstance(t, gettext.NullTranslations)
    finally:
        humanize.i18n.deactivate()
