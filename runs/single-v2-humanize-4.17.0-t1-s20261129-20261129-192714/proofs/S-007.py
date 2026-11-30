import humanize
def test_activate_default_path():
    # docstring: path defaults to the package locale folder; FileNotFoundError only
    # if the folder cannot be found. The package ships locale/.
    try:
        humanize.i18n.activate("fr_FR")
    finally:
        humanize.i18n.deactivate()
