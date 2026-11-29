"""Self-tests for seal.py: the tree hash catches any change and ignores file order and caches."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seal  # noqa: E402


def make(tmp: Path, files: dict[str, bytes]) -> Path:
    for rel, data in files.items():
        p = tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    return tmp


def test_same_content_same_hash(tmp_path):
    a = make(tmp_path / "a", {"x.json": b"1", "d/y.patch": b"2"})
    b = make(tmp_path / "b", {"d/y.patch": b"2", "x.json": b"1"})
    assert seal.tree_hash(a) == seal.tree_hash(b)


def test_one_byte_changes_hash(tmp_path):
    a = make(tmp_path / "a", {"x.json": b"1"})
    h = seal.tree_hash(a)
    (a / "x.json").write_bytes(b"2")
    assert seal.tree_hash(a) != h


def test_rename_or_extra_file_changes_hash(tmp_path):
    a = make(tmp_path / "a", {"x.json": b"1"})
    h = seal.tree_hash(a)
    (a / "x.json").rename(a / "z.json")
    assert seal.tree_hash(a) != h
    (a / "z.json").rename(a / "x.json")
    assert seal.tree_hash(a) == h
    (a / "extra.txt").write_bytes(b"")
    assert seal.tree_hash(a) != h


def test_line_endings_matter(tmp_path):
    a = make(tmp_path / "a", {"x.json": b"a\nb\n"})
    b = make(tmp_path / "b", {"x.json": b"a\r\nb\r\n"})
    assert seal.tree_hash(a) != seal.tree_hash(b)


def test_caches_ignored(tmp_path):
    a = make(tmp_path / "a", {"m.py": b"x = 1\n"})
    h = seal.tree_hash(a)
    make(a, {"__pycache__/m.cpython-313.pyc": b"junk", "n.pyc": b"junk"})
    assert seal.tree_hash(a) == h


def test_render_parse_roundtrip():
    s = {"b1": {"manifest_sha256": "aa", "work_tree_sha256": "bb"}, "b2": {"manifest_sha256": "cc"}}
    assert seal.parse(seal.render(s)) == s
