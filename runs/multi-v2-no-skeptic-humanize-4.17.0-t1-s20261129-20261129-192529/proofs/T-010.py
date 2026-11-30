import humanize


def test_activate_default_path_finds_bundled_locale():
    # activate docstring: path is optional; FileNotFoundError is raised only
    # "If humanize cannot find the locale folder" - but fr_FR is bundled.
    try:
        humanize.activate("fr_FR")
        assert humanize.naturalsize(1000) is not None
    finally:
        humanize.deactivate()
