import humanize
from humanize import i18n


def test_default_locale_path_found():
    # activate docstring: `path` is optional; FileNotFoundError is only for when
    # humanize cannot find the locale folder, but the bundled folder exists.
    p = i18n._get_default_locale_path()
    assert p is not None
    assert p.is_dir()
    assert (p / "fr_FR").is_dir()


def test_activate_default_path_no_cannot_determinate():
    try:
        try:
            humanize.i18n.activate("fr_FR")
        except FileNotFoundError as e:
            assert "cannot determinate the default location" not in str(e)
    finally:
        humanize.i18n.deactivate()
