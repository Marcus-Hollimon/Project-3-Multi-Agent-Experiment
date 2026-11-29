"""Offline tests of the single-agent baseline (harness/single.py): scripted fake agent, no LLM."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import grade  # noqa: E402
import orchestrate  # noqa: E402
import single  # noqa: E402
from test_grade import BUG1, BUG2, ORIGINAL, _patch, _write_lib  # noqa: E402
from test_orchestrate import FILE, GOOD, PASSING, toy  # noqa: E402,F401


def finding(fn, **k):
    return {"file": FILE, "function": fn, "line": 6, "description": f"{fn} misbehaves", **k}


def make_runner(bugs, calls):
    def runner(role, prompt, workdir, agent_dir, max_budget_usd=None, **_):
        ws = Path(workdir)
        calls.append({"role": role, "budget": max_budget_usd, "repair": Path(agent_dir).name.endswith("-repair")})
        for name, text in (("tests/proof_1.py", GOOD["clamp"]), ("tests/proof_2.py", PASSING)):
            (ws / name).parent.mkdir(parents=True, exist_ok=True)
            (ws / name).write_text(text, encoding="utf-8")
        (ws / "outside.py").write_text(GOOD["first"], encoding="utf-8")
        (ws / "bugs.json").write_text(bugs if isinstance(bugs, str) else json.dumps(bugs), encoding="utf-8")
        Path(agent_dir).mkdir(parents=True, exist_ok=True)
        return {"result": "DONE", "usage": {"role": role, "cost_usd": 0.4}, "compactions": [], "raw": {}}
    return runner


BUGS = {"findings": [
    finding("clamp", status="proven", test_file="tests/proof_1.py"),
    finding("first", status="proven", test_file="tests/proof_2.py"),        # passes on buggy code
    finding("first", status="cannot_prove"),
    finding("first", status="proven", test_file="tests/missing.py"),
]}


def test_single_run_prechecks_and_grades(toy):
    tmp, cfg = toy
    cfg.system, cfg.prompt_version, cfg.run_budget_usd = "single-v1", "v1", 1.5
    calls = []
    run = single.SingleRun(cfg, runner=make_runner(BUGS, calls), run_id="s", runs_dir=tmp / "runs")
    assert run.execute()["status"] == "complete"
    assert calls == [{"role": "single", "budget": 1.5, "repair": False}]   # one call, the whole budget
    rep = json.loads((run.dir / "report.json").read_text(encoding="utf-8"))
    assert [(f["id"], f["state"]) for f in rep["findings"]] == [
        ("S-001", "proven"), ("S-002", "unproven"), ("S-003", "unproven"), ("S-004", "unproven")]
    assert rep["findings"][0]["test_file"] == "proofs/S-001.py" and "skeptic" not in rep["findings"][0]
    fnd = {f["id"]: f for f in json.loads((run.dir / "findings.json").read_text(encoding="utf-8"))["findings"]}
    assert fnd["S-002"]["reason"] == "test does not fail (pass)"
    assert fnd["S-004"]["reason"] == "test file missing"
    cfg_rec = json.loads((run.dir / "config.json").read_text(encoding="utf-8"))
    assert list(cfg_rec["prompts"]) == ["single.v1.md"] and cfg_rec["system"] == "single-v1"
    assert (run.dir / "agents" / "single" / "outputs" / "tests" / "proof_2.py").is_file()

    original = _write_lib(tmp / "original", ORIGINAL)
    singles = {}
    for bid, code in (("BUG-1", BUG1), ("BUG-2", BUG2)):
        (tmp / f"{bid}.patch").write_text(_patch(code), encoding="utf-8", newline="\n")
        singles[bid] = tmp / f"{bid}.patch"
    bugs = [{"bug_id": "BUG-1", "file": FILE, "function": "clamp", "line": 6},
            {"bug_id": "BUG-2", "file": FILE, "function": "first", "line": 12}]
    g = grade.grade(rep, run.dir, grade.Benchmark("toy", original, Path(cfg.work_dir), singles, bugs))
    assert g["metrics"]["recall"] == 0.5 and g["metrics"]["precision"] == 1.0
    assert g["metrics"]["skeptic_judged"] == 0


def test_test_file_outside_workspace_is_not_used(toy):
    tmp, cfg = toy
    cfg.system, cfg.prompt_version = "single-v1", "v1"
    bugs = {"findings": [finding("first", status="proven", test_file="../outside.py")]}
    run = single.SingleRun(cfg, runner=make_runner(bugs, []), run_id="o", runs_dir=tmp / "runs")
    run.execute()
    rep = json.loads((run.dir / "report.json").read_text(encoding="utf-8"))
    assert rep["findings"][0]["state"] == "unproven"


def test_invalid_output_gets_one_repair_with_remaining_budget_then_salvage(toy):
    tmp, cfg = toy
    cfg.system, cfg.prompt_version, cfg.run_budget_usd = "single-v1", "v1", 1.0
    bad = {"findings": [finding("clamp", status="proven", test_file="tests/proof_1.py"),
                        finding("first")]}                                 # second lacks "status"
    calls = []
    run = single.SingleRun(cfg, runner=make_runner(bad, calls), run_id="r", runs_dir=tmp / "runs")
    run.execute()
    assert [c["repair"] for c in calls] == [False, True]
    assert calls[1]["budget"] == pytest.approx(0.6)                        # 1.0 minus the first call's 0.4
    rep = json.loads((run.dir / "report.json").read_text(encoding="utf-8"))
    assert [(f["function"], f["state"]) for f in rep["findings"]] == [("clamp", "proven")]
    assert json.loads((run.dir / "bugs.json").read_text(encoding="utf-8"))["salvaged"] is True


def test_reference_cost_uses_complete_untruncated_runs_only(tmp_path):
    def mk(name, system, cost, status="complete", truncated=False, bench="humanize-dev"):
        d = tmp_path / name
        d.mkdir()
        for f, data in (("config.json", {"system": system, "benchmark": bench}),
                        ("status.json", {"status": status, "truncated": truncated}),
                        ("usage_summary.json", {"total": {"cost_usd": cost}})):
            (d / f).write_text(json.dumps(data), encoding="utf-8")
    mk("a", "multi-v2", 1.0)
    mk("b", "multi-v2", 2.0)
    mk("c", "multi-v2", 9.0, status="invalid")
    mk("d", "multi-v2", 9.0, truncated=True)
    mk("e", "multi-v2", 9.0, bench="humanize")
    mk("f", "multi-v1", 9.0)
    assert single.reference_cost("multi-v2", "humanize-dev", tmp_path) == (1.5, ["a", "b"])
    with pytest.raises(SystemExit):
        single.reference_cost("multi-v3", "humanize-dev", tmp_path)


def test_single_prompt_fills():
    for v in ("v1", "v2"):
        assert "{{" not in orchestrate.prompt_text("single", v, modules="m", max_findings="20")
