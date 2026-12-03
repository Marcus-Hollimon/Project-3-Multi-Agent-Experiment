import gettext
import struct

import humanize
from humanize import i18n


def _write_mo(path, entries):
    keys = sorted(entries)
    ids = b""
    strs = b""
    offs = []
    for k in keys:
        kb, vb = k.encode(), entries[k].encode()
        offs.append((len(ids), len(kb), len(strs), len(vb)))
        ids += kb + b"\0"
        strs += vb + b"\0"
    n = len(keys)
    keystart = 28 + 16 * n
    valstart = keystart + len(ids)
    out = struct.pack("<7I", 0x950412DE, 0, n, 28, 28 + 8 * n, 0, 0)
    for o, l, _, _ in offs:
        out += struct.pack("<II", l, keystart + o)
    for _, _, o, l in offs:
        out += struct.pack("<II", l, valstart + o)
    path.write_bytes(out + ids + strs)


def test_activate_first_time_returns_translation(tmp_path):
    # docstring: "Returns: gettext.NullTranslations: Translation object for the
    # selected locale."
    d = tmp_path / "fr_FR" / "LC_MESSAGES"
    d.mkdir(parents=True)
    _write_mo(d / "humanize.mo", {"hello": "bonjour"})
    i18n._TRANSLATIONS.pop("fr_FR", None)
    try:
        t = i18n.activate("fr_FR", path=str(tmp_path))
        assert isinstance(t, gettext.NullTranslations)
        assert t.gettext("hello") == "bonjour"
    finally:
        i18n.deactivate()
        i18n._TRANSLATIONS.pop("fr_FR", None)
