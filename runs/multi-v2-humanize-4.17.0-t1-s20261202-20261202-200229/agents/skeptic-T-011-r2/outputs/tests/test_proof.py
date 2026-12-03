import ast
import datetime as dt
import re
import struct
from pathlib import Path

import humanize
import humanize.i18n as i18n

PO = Path(humanize.__file__).parent / "locale" / "fr_FR" / "LC_MESSAGES" / "humanize.po"


def _parse_po(text):
    entries, cur, state = {}, {}, {"key": None}

    def flush():
        if "msgid" not in cur:
            return
        mid = cur["msgid"]
        if "msgid_plural" in cur:
            mid += "\0" + cur["msgid_plural"]
            parts, i = [], 0
            while f"msgstr[{i}]" in cur:
                parts.append(cur[f"msgstr[{i}]"])
                i += 1
            val = "\0".join(parts)
        else:
            val = cur.get("msgstr", "")
        if "msgctxt" in cur:
            mid = cur["msgctxt"] + "\x04" + mid
        entries[mid] = val

    for line in text.splitlines() + [""]:
        line = line.strip()
        if not line:
            flush()
            cur.clear()
            state["key"] = None
        elif line.startswith("#"):
            continue
        else:
            m = re.match(r'(msgctxt|msgid_plural|msgid|msgstr(?:\[\d+\])?)\s+(".*")$', line)
            if m:
                state["key"] = m.group(1)
                cur[state["key"]] = ast.literal_eval(m.group(2))
            elif line.startswith('"') and state["key"]:
                cur[state["key"]] += ast.literal_eval(line)
    return entries


def _write_mo(entries, path):
    items = sorted((k.encode(), v.encode()) for k, v in entries.items() if v)
    n = len(items)
    ks = b"".join(k + b"\0" for k, _ in items)
    vs = b"".join(v + b"\0" for _, v in items)
    kstart = 28 + n * 16
    vstart = kstart + len(ks)
    ktab = vtab = b""
    ko = vo = 0
    for k, v in items:
        ktab += struct.pack("<II", len(k), kstart + ko)
        ko += len(k) + 1
        vtab += struct.pack("<II", len(v), vstart + vo)
        vo += len(v) + 1
    header = struct.pack("<IIIIIII", 0x950412DE, 0, n, 28, 28 + n * 8, 0, 0)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(header + ktab + vtab + ks + vs)


def test_activate_loads_uncached_locale(tmp_path):
    # docstring of activate(): "Set `locale` as the current locale for the calling
    # thread. Search for locale in directory `path`." / Returns "Translation object
    # for the selected locale."  A locale not yet cached must be loaded from `path`.
    _write_mo(
        _parse_po(PO.read_text(encoding="utf-8")),
        tmp_path / "fr_FR" / "LC_MESSAGES" / "humanize.mo",
    )
    i18n._TRANSLATIONS.pop("fr_FR", None)
    try:
        t = i18n.activate("fr_FR", path=tmp_path)
        assert t is not None
        assert humanize.naturaldelta(dt.timedelta(days=3)) == "3 jours"
    finally:
        i18n.deactivate()
        i18n._TRANSLATIONS.pop("fr_FR", None)
