"""Single-agent baseline (spec 04): one agent does the whole job alone. Plain Python, no LLM.

    python harness/single.py --benchmark humanize-dev --grade                 # budget = mean multi-v2 cost
    python harness/single.py --benchmark humanize-dev --budget-usd 1.50       # explicit budget

What is the same as the multi-agent system (so the comparison tests the architecture only):
  - model and effort (D-015), tools, sandbox hook, 300k auto-compaction with NOTES.md,
  - a fresh, leak-checked copy of the buggy code outside the repo,
  - the deterministic pre-check: this script re-runs every claimed proof on a FRESH copy of the
    buggy code, and a test that does not fail there is reported as unproven (D-032),
  - the same report format, so harness/grade.py grades it unchanged.
What differs: one agent instead of a team, no skeptic, no retry loop, and a single spending cap
equal to the multi-agent system's mean cost per run on the same benchmark (spec 04).
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from statistics import mean

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grade  # noqa: E402
import orchestrate  # noqa: E402
import schema  # noqa: E402
from agent_runner import DEFAULT_EFFORT, DEFAULT_MODEL, ROOT, run_agent  # noqa: E402

PROMPT_VERSION = "v2"   # v1 -> v2: coverage rule (D-033)
MIN_CALL_BUDGET = 0.05


def reference_cost(system: str, benchmark: str, runs_dir: Path | None = None) -> tuple[float, list[str]]:
    """Mean cost of the complete, untruncated runs of `system` on `benchmark`."""
    costs, ids = [], []
    for d in sorted((runs_dir or ROOT / "runs").iterdir()):
        try:
            cfg = json.loads((d / "config.json").read_text(encoding="utf-8"))
            st = json.loads((d / "status.json").read_text(encoding="utf-8"))
            u = json.loads((d / "usage_summary.json").read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if (cfg.get("system") == system and cfg.get("benchmark") == benchmark
                and st.get("status") == "complete" and not st.get("truncated")):
            costs.append(u["total"]["cost_usd"])
            ids.append(d.name)
    if not costs:
        raise SystemExit(f"no complete {system} runs on {benchmark} to set the budget from")
    return round(mean(costs), 4), ids


class SingleRun(orchestrate.Run):
    def __init__(self, cfg: orchestrate.Config, runner=run_agent, **kw):
        super().__init__(cfg, runner=runner, **kw)
        inner = self.runner
        # One budget for the whole task: a schema-repair call only gets what is left of it.
        self.runner = lambda **a: inner(**{**a, "max_budget_usd": max(
            MIN_CALL_BUDGET, round(self.cfg.run_budget_usd - self.spent(), 4))})

    def save_outputs(self, ws: Path, rec: Path, out_file: str) -> None:
        out = rec / "outputs"
        if (ws / out_file).is_file():
            out.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ws / out_file, out / out_file)
        if (ws / "tests").is_dir():
            shutil.copytree(ws / "tests", out / "tests", dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".pytest_cache"))

    @staticmethod
    def salvage(file: Path) -> list[dict]:
        """If bugs.json as a whole is invalid (e.g. the agent was stopped mid-write), keep the
        entries that are individually valid. Unparseable JSON yields nothing."""
        try:
            data = json.loads(file.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError):
            return []
        items = data.get("findings", []) if isinstance(data, dict) else []
        item_schema = schema.load("bugs")["properties"]["findings"]["items"]
        return [f for f in items if isinstance(f, dict) and not schema.errors(f, item_schema)]

    def stage_single(self) -> list[dict]:
        modules = sorted({m for shard in self.cfg.shards for m in shard})
        ws = self.workspace("single", {})
        prompt = orchestrate.prompt_text(
            "single", self.cfg.prompt_version, max_findings=str(self.cfg.max_triaged),
            modules=", ".join(f"`{self.cfg.package_dir}/{m}`" for m in modules))
        data = self.call("single", "single", "single", prompt, ws, "bugs.json", "bugs")
        found = data["findings"] if data else self.salvage(ws / "bugs.json")
        if data is None:
            self.log(stage="single", salvaged=len(found))
        found = found[: self.cfg.max_triaged]
        write_json = orchestrate.write_json
        write_json(self.dir / "bugs.json", {"findings": found, "salvaged": data is None})

        results = []
        for i, f in enumerate(found, 1):
            c = {**f, "id": f"S-{i:03d}"}
            rec_test = None
            if f.get("test_file"):
                p = (ws / f["test_file"]).resolve()
                kept = self.dir / "agents" / "single" / "outputs" / f["test_file"]
                if ws.resolve() in p.parents and p.is_file() and kept.is_file():
                    rec_test = kept
            if f["status"] != "proven":
                results.append({"candidate": c, "state": "unproven", "reason": "agent could not prove it",
                                "history": []})
            elif rec_test is None:
                results.append({"candidate": c, "state": "unproven", "reason": "test file missing",
                                "history": []})
            else:
                status, _ = self.check_fails(rec_test, self.base / f"check-{c['id']}")
                ok = grade.fails(status)
                results.append({"candidate": c, "state": "proven" if ok else "unproven",
                                "reason": None if ok else f"test does not fail ({status})",
                                "test": rec_test if ok else None,
                                "history": [{"orchestrator_check": status}]})
            self.log(stage="check", finding=c["id"], state=results[-1]["state"])
        return results

    def prompt_files(self) -> list[Path]:
        return [orchestrate.AGENTS / f"single.{self.cfg.prompt_version}.md"]

    def execute(self) -> dict:
        # Same record-keeping as the multi-agent run; only the stages differ.
        self.stage_map = lambda: {}                                  # type: ignore[method-assign]
        self.stage_hunt = lambda cmap: []                            # type: ignore[method-assign]
        self.stage_triage = lambda cmap, cands: []                   # type: ignore[method-assign]
        self.stage_prove = lambda cands, cmap: self.stage_single()  # type: ignore[method-assign]
        return super().execute()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--benchmark", required=True)
    ap.add_argument("--grade", action="store_true", help="run harness/grade.py afterwards")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--budget-usd", type=float, help="explicit budget for the whole task")
    g.add_argument("--budget-from", default=f"multi-{orchestrate.PROMPT_VERSION}",
                   help="system whose mean cost on this benchmark sets the budget (default: %(default)s)")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--effort", default=DEFAULT_EFFORT)
    ap.add_argument("--note", default="")
    ap.add_argument("--prompt-version", default=PROMPT_VERSION)
    a = ap.parse_args()
    if a.budget_usd is not None:
        budget, source = a.budget_usd, {"explicit": a.budget_usd}
    else:
        budget, ids = reference_cost(a.budget_from, a.benchmark)
        source = {"mean_cost_of": a.budget_from, "runs": ids}
    note = (a.note + " " if a.note else "") + "budget: " + json.dumps(source)
    cfg = orchestrate.Config(benchmark=a.benchmark, system=f"single-{a.prompt_version}",
                             prompt_version=a.prompt_version, model=a.model, effort=a.effort,
                             agent_budget_usd=budget, run_budget_usd=budget, workers=1, note=note)
    run = SingleRun(cfg)
    status = run.execute()
    print(json.dumps({"run_dir": run.dir.relative_to(ROOT).as_posix(), "budget_usd": budget, **status,
                      "usage": run.usage_summary()["total"]}, indent=2))
    if a.grade:
        subprocess.run([grade.DEFAULT_PYTHON, str(ROOT / "harness" / "grade.py"), "--run-dir", str(run.dir)],
                       check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
