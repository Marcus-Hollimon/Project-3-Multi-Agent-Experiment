import humanize


def test_activate_none_is_no_translation():
    # docstring: "If `None`, defaults to no translation. Similar to calling deactivate()."
    result = humanize.i18n.activate(None)
    assert result is humanize.i18n._TRANSLATIONS[None]
    assert humanize.i18n._CURRENT.locale is None
