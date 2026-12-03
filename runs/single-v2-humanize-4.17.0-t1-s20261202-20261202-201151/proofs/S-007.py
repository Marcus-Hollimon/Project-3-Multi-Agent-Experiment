import humanize
def test_x():
    # activate docs: sets locale, searching translations; must not raise KeyError
    try:
        humanize.i18n.activate("fr_FR")
    finally:
        humanize.i18n.deactivate()
