import gettext
import humanize


def test_activate_first_time_returns_translation():
    # docstring: "Returns: Translation object for the selected locale."
    try:
        t = humanize.i18n.activate("fr_FR")
    finally:
        humanize.i18n.deactivate()
    assert isinstance(t, gettext.NullTranslations)
