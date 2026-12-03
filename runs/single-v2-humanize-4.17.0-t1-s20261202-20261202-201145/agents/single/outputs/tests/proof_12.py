import humanize
def test_p():
    # i18n.activate: activating a locale loads its translation
    try:
        humanize.i18n.activate("de_DE")
        assert humanize.naturaldelta(120) == "2 Minuten"
    finally:
        humanize.i18n.deactivate()
