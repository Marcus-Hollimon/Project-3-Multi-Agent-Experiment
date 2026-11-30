import humanize
from humanize import i18n


def test_default_locale_path_found():
    # activate docstring: `path` defaults to the bundled 'locale' folder;
    # FileNotFoundError only if that folder cannot be found. The package is
    # importable, so the default path must be found and exist.
    p = i18n._get_default_locale_path()
    assert p is not None
    assert p.name == "locale"
    assert p.exists()


def test_activate_default_path_does_not_report_unknown_location():
    try:
        try:
            humanize.i18n.activate("fr_FR")
        except FileNotFoundError as e:
            # Only acceptable if the failure is not about locating the folder
            assert "cannot determinate" not in str(e)
    finally:
        humanize.i18n.deactivate()
