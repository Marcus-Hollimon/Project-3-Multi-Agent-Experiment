import humanize.i18n as i
def test_p():
    # docs: activate(None) "defaults to no translation. Similar to calling deactivate()"
    i.activate(None)
    assert i.get_translation() is i._TRANSLATIONS[None]
