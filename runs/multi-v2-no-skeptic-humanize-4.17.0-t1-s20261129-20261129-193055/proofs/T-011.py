import humanize


def test_activate_default_path_loads_bundled_locale():
    # docs: activate() searches the bundled locale folder by default; FileNotFoundError
    # only if the folder cannot be found (it exists in the package).
    try:
        humanize.i18n.activate("fr_FR")
        assert humanize.naturaltime(3600 * 3) != "3 hours ago"
        assert humanize.intcomma(1234567) == "1 234 567"
    finally:
        humanize.i18n.deactivate()
