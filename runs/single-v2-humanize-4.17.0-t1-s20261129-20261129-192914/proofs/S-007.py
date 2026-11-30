import humanize
def test_p():
    # docs: activate(locale) searches default locale folder when path not given
    try:
        humanize.activate("fr_FR")
    finally:
        humanize.deactivate()
