import humanize
from humanize import *
def test_x():
    # docstring: activate(locale) sets current locale; must load translation
    try:
        humanize.i18n.activate("fr_FR")
        assert humanize.naturalsize(1000) == "1,0 kB"
    finally:
        humanize.i18n.deactivate()
