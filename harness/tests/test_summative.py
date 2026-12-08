"""Offline tests of the summative-evaluation scripts: harness/overlap.py and harness/dev_tokens.py."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import dev_tokens  # noqa: E402
import overlap  # noqa: E402

BUGS = [
    {"bug_id": "INJ-001", "source": "injected", "file": "src/lib/a.py", "function": "f"},
    {"bug_id": "INJ-002", "source": "injected", "file": "src/lib/b.py", "function": "Cls.g"},
    {"bug_id": "HIST-001", "source": "historical", "files": ["src/lib/c.py"], "functions": ["src/lib/c.py::h"]},
]


def cand(hunter, file, function):
    return {"hunter": hunter, "file": file, "function": function}


def test_overlap_counts_duplicates_and_hunters_per_bug(tmp_path):
    run = tmp_path / "run"
    run.mkdir()
    cands = [cand("h-logic-s1", "src/lib/a.py", "f"), cand("h-state-s1", "src/lib/a.py", "f"),
             cand("h-errors-s1", "src/lib/a.py", "f"),          # three hunters, one bug
             cand("h-logic-s2", "src/lib/b.py", "g"),            # method name matched without the class
             cand("h-logic-s2", "src/lib/z.py", "nothing")]      # no planted bug here
    (run / "candidates.json").write_text(json.dumps({"candidates": cands}))
    (run / "triaged.json").write_text(json.dumps({"candidates": [
        {"merged_from": ["H-1", "H-2", "H-3"]}, {"merged_from": ["H-4"]}, {"merged_from": ["H-5"]}], "dropped": []}))
    r = overlap.run_overlap(run, BUGS)
    assert r["hunters"] == 4 and r["candidates"] == 5 and r["triaged"] == 3
    assert r["duplicate_share"] == 0.4                     # 2 of 5 candidates merged into another
    assert r["bugs_located"] == 2
    assert r["hunters_per_located_bug"] == 2.0             # (3 + 1) / 2
    assert r["bugs_named_by_one_hunter"] == 1
    assert r["named_by"]["INJ-001"] == ["h-errors-s1", "h-logic-s1", "h-state-s1"]


def test_overlap_separates_a_stray_generalist_from_the_specialists(tmp_path):
    # D-043: a specialist team run that also had a generalist (D-041) is measured with and without it
    run = tmp_path / "run"
    run.mkdir()
    cands = [dict(cand("hunter-logic-s1", "src/lib/a.py", "f"), id="H-1"),
             dict(cand("hunter-state-s1", "src/lib/a.py", "f"), id="H-2"),
             dict(cand("hunter-generalist-s1", "src/lib/a.py", "f"), id="H-3"),
             dict(cand("hunter-generalist-s1", "src/lib/b.py", "g"), id="H-4")]
    (run / "candidates.json").write_text(json.dumps({"candidates": cands}))
    (run / "triaged.json").write_text(json.dumps({"candidates": [
        {"merged_from": ["H-1", "H-2", "H-3"]}, {"merged_from": ["H-4"]}], "dropped": []}))
    r = overlap.run_overlap(run, BUGS)
    assert r["generalist_in_team"] and r["duplicate_share"] == 0.5 and r["bugs_located"] == 2
    sp = r["specialists_only"]
    assert sp["candidates"] == 2 and sp["duplicate_share"] == 0.5   # H-1 and H-2 still merged together
    assert sp["bugs_located"] == 1 and sp["hunters_per_located_bug"] == 2.0


def test_overlap_skips_runs_without_a_hunt_stage(tmp_path):
    (tmp_path / "single").mkdir()
    assert overlap.run_overlap(tmp_path / "single", BUGS) is None


def _line(**o):
    return json.dumps(o) + "\n"


def test_dev_tokens_dedupes_calls_and_assigns_them_to_prompts(tmp_path, monkeypatch):
    monkeypatch.setattr(dev_tokens, "log_prompts", lambda: [(1, "build the site"), (2, "push it")])
    use = {"input_tokens": 3, "output_tokens": 10, "cache_read_input_tokens": 100, "cache_creation_input_tokens": 5}
    f = tmp_path / "t.jsonl"
    f.write_text("".join([
        _line(type="user", timestamp="2026-11-29T01:00:00Z", message={"content": "Build the site"}),
        # one API call logged twice (two content blocks); the later line carries the final output count
        _line(type="assistant", timestamp="2026-11-29T01:00:05Z", message={"id": "m1", "model": "opus", "usage": {**use, "output_tokens": 4}}),
        _line(type="assistant", timestamp="2026-11-29T01:00:06Z", message={"id": "m1", "model": "opus", "usage": use}),
        _line(type="user", timestamp="2026-11-29T01:00:07Z", message={"content": [{"type": "tool_result", "content": "x"}]}),
        _line(type="user", timestamp="2026-11-29T01:00:08Z", message={"content": [{"type": "text", "text": "<system-reminder>x</system-reminder>"}]}),
        _line(type="system", subtype="compact_boundary", timestamp="2026-11-29T02:00:00Z",
              compactMetadata={"trigger": "manual", "preTokens": 200000}),
        _line(type="user", isCompactSummary=True, timestamp="2026-11-29T02:00:01Z", message={"content": "summary"}),
        _line(type="user", timestamp="2026-11-29T03:00:00Z", message={"content": "push it"}),
        _line(type="assistant", timestamp="2026-11-29T03:00:02Z", message={"id": "m2", "model": "opus", "usage": use}),
        _line(type="assistant", timestamp="2026-11-29T03:00:03Z", message={"id": "m3", "model": "<synthetic>", "usage": use}),
    ]))
    d = dev_tokens.collect([f])
    assert d["calls"] == 2
    assert d["total"]["output_tokens"] == 20 and d["total"]["cache_read_input_tokens"] == 200
    assert [(p["entry"], p["calls"]) for p in d["prompts"]] == [(1, 1), (2, 1)]
    assert d["compactions"] == [{"ts": "2026-11-29T02:00:00Z", "pre_tokens": 200000, "trigger": "manual"}]
    assert d["series"][0]["context"] == 108
    assert "Build the site" not in json.dumps(d)           # no transcript text in the output


def test_control_workspace_is_the_unmodified_library_in_the_benchmark_layout(tmp_path):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "benchmark"))
    import control  # noqa: E402
    import inject  # noqa: E402
    import seal  # noqa: E402
    d = control.build(tmp_path)
    work = d / "work"
    assert seal.tree_hash(work / "src") == seal.tree_hash(inject.VENDOR / "src")       # byte-identical source
    real = inject.ROOT / "benchmark" / "build" / "humanize-4.17.0-t1-s20261129" / "work"
    if real.is_dir():   # same files as a buggy workspace, apart from the source contents
        rel = lambda root: sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if "__pycache__" not in p.parts)
        assert rel(work) == rel(real)
    s = json.loads((d / "summary.json").read_text())
    assert s["control"] is True and s["bugs"] == 0
