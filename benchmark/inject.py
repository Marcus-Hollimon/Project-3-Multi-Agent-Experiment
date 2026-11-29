"""Deterministic bug injector for the Proof-Backed Bug Hunt benchmark.

No AI is involved anywhere in this file. Given a seed, it:
  1. finds every place in the pristine library where one of the mutation
     operators in specs/02-benchmark.md applies (using Python's AST),
  2. shuffles those candidates with the seed,
  3. tries them one at a time against the library's own test suite and keeps a
     mutant only if (a) the code still compiles, (b) the suite runs, and
     (c) at least one test in the hidden tests/ folder fails ("validity filter"),
  4. keeps at most one bug per function, and balances operators,
  5. writes the visible buggy workspace and the sealed answer key.

Usage:
  python benchmark/inject.py --seed 1 --count 20
  python benchmark/inject.py --seed 0 --count 3 --id humanize-dev     # small dev fixture

Same seed + same vendored library = byte-identical output.
"""

from __future__ import annotations

import argparse
import ast
import difflib
import hashlib
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENDOR = ROOT / "benchmark" / "vendor" / "humanize-4.17.0"
PKG_REL = Path("src") / "humanize"
# Modules that may receive bugs. __init__ (re-exports) and _version are excluded.
TARGET_MODULES = ["filesize.py", "i18n.py", "lists.py", "number.py", "time.py"]
LIBRARY, VERSION = "humanize", "4.17.0"
TEST_TIMEOUT_S = 120

OPERATORS = [
    "comparison_boundary",
    "arith_off_by_one",
    "bool_op_swap",
    "condition_negation",
    "dropped_guard",
    "wrong_constant",
    "return_swap",
]

# D-020: operators that operator_spread.py showed to be consistently low get first pick until
# they reach this many bugs (if enough valid sites exist). comparison_boundary has 31 sites but
# only 18 valid mutants in 5 functions, so other operators usually took those functions first
# (mean 0.8 per build over seeds 1-5 before this boost).
BOOST_FLOOR = {"comparison_boundary": 3}


# --------------------------------------------------------------------------- #
# Candidate discovery
# --------------------------------------------------------------------------- #
@dataclass
class Edit:
    """A single text replacement, in UTF-8 byte offsets of the original file."""

    file: str  # relative to the library root, forward slashes
    start: int
    end: int
    original: str
    mutated: str


@dataclass
class Candidate:
    operator: str
    file: str
    function: str
    line: int
    edit: Edit
    description: str = ""


class _Lines:
    """Convert AST (line, utf-8 column) positions into absolute byte offsets."""

    def __init__(self, data: bytes):
        self.data = data
        self.starts = [0]
        for i, b in enumerate(data):
            if b == 0x0A:
                self.starts.append(i + 1)

    def off(self, line: int, col: int) -> int:
        return self.starts[line - 1] + col

    def span(self, node: ast.AST) -> tuple[int, int]:
        return (
            self.off(node.lineno, node.col_offset),
            self.off(node.end_lineno, node.end_col_offset),
        )

    def text(self, a: int, b: int) -> str:
        return self.data[a:b].decode("utf-8")

    def line_span(self, first: int, last: int) -> tuple[int, int]:
        a = self.starts[first - 1]
        b = self.starts[last] if last < len(self.starts) else len(self.data)
        return a, b


_CMP_SWAP = {ast.Lt: ("<", "<="), ast.LtE: ("<=", "<"), ast.Gt: (">", ">="), ast.GtE: (">=", ">")}


class _Finder(ast.NodeVisitor):
    def __init__(self, rel: str, data: bytes, rng: random.Random):
        self.rel, self.L, self.rng = rel, _Lines(data), rng
        self.out: list[Candidate] = []
        self.func_stack: list[ast.AST] = []
        self.name_stack: list[str] = []
        self.parents: dict[ast.AST, ast.AST] = {}

    # -- helpers ---------------------------------------------------------- #
    def _func(self) -> str | None:
        return ".".join(self.name_stack) if self.func_stack else None

    def _add(self, op: str, node: ast.AST, a: int, b: int, new: str, desc: str) -> None:
        fn = self._func()
        if fn is None:  # one-bug-per-function needs an enclosing function
            return
        old = self.L.text(a, b)
        if old == new:
            return
        self.out.append(
            Candidate(op, self.rel, fn, node.lineno, Edit(self.rel, a, b, old, new), desc)
        )

    def generic_visit(self, node: ast.AST) -> None:
        for child in ast.iter_child_nodes(node):
            self.parents[child] = node
        super().generic_visit(node)

    def _visit_scope(self, node, is_func: bool) -> None:
        self.name_stack.append(node.name)
        if is_func:
            self.func_stack.append(node)
            self._defaults(node)
        self.generic_visit(node)
        if is_func:
            self.func_stack.pop()
        self.name_stack.pop()

    def visit_FunctionDef(self, node):  # noqa: N802
        self._visit_scope(node, True)

    visit_AsyncFunctionDef = visit_FunctionDef  # noqa: N815

    def visit_ClassDef(self, node):  # noqa: N802
        self._visit_scope(node, False)

    # -- operators -------------------------------------------------------- #
    def visit_Compare(self, node):  # noqa: N802  comparison_boundary
        if len(node.ops) == 1 and type(node.ops[0]) in _CMP_SWAP:
            old_op, new_op = _CMP_SWAP[type(node.ops[0])]
            a = self.L.span(node.left)[1]
            b = self.L.span(node.comparators[0])[0]
            gap = self.L.text(a, b)
            m = re.search(re.escape(old_op) + r"(?![=<>])", gap)
            if m:
                s = a + len(gap[: m.start()].encode())
                e = s + len(old_op)
                self._add("comparison_boundary", node, s, e, new_op, f"`{old_op}` -> `{new_op}`")
        self.generic_visit(node)

    def visit_Constant(self, node):  # noqa: N802  arith_off_by_one / wrong_constant
        parent = self.parents.get(node)
        is_int = isinstance(node.value, int) and not isinstance(node.value, bool)
        if is_int and parent is not None:
            in_arith = isinstance(parent, ast.BinOp) and isinstance(parent.op, (ast.Add, ast.Sub))
            in_slice = isinstance(parent, ast.Slice) or (
                isinstance(parent, ast.Subscript) and parent.slice is node
            )
            if in_arith or in_slice:
                a, b = self.L.span(node)
                text = self.L.text(a, b)
                if text.isdigit():
                    self._add("arith_off_by_one", node, a, b, str(node.value + 1),
                              f"`{text}` -> `{node.value + 1}`")
        if isinstance(parent, ast.Return) and parent.value is node:
            self._wrong_constant(node)
        self.generic_visit(node)

    def _wrong_constant(self, node: ast.Constant) -> None:
        a, b = self.L.span(node)
        text = self.L.text(a, b)
        v = node.value
        if isinstance(v, bool):
            new = "False" if v else "True"
        elif isinstance(v, int):
            if not text.isdigit():
                return
            new = {0: "1", 1: "0"}.get(v, str(v + 1))
        elif v == "" and text in ('""', "''"):
            new = '" "'
        else:
            return
        self._add("wrong_constant", node, a, b, new, f"`{text}` -> `{new}`")

    def _defaults(self, fn) -> None:
        for d in list(fn.args.defaults) + [d for d in fn.args.kw_defaults if d is not None]:
            if isinstance(d, ast.Constant):  # called while fn is on func_stack
                self._wrong_constant(d)

    def visit_BoolOp(self, node):  # noqa: N802  bool_op_swap
        old, new = (" and ", " or ") if isinstance(node.op, ast.And) else (" or ", " and ")
        a = self.L.span(node.values[0])[1]
        b = self.L.span(node.values[1])[0]
        gap = self.L.text(a, b)
        word = old.strip()
        m = re.search(r"\b" + word + r"\b", gap)
        if m:
            s = a + len(gap[: m.start()].encode())
            self._add("bool_op_swap", node, s, s + len(word), new.strip(), f"`{word}` -> `{new.strip()}`")
        self.generic_visit(node)

    def visit_If(self, node):  # noqa: N802  condition_negation / dropped_guard
        test_src = ast.unparse(node.test)
        skip = "TYPE_CHECKING" in test_src or "__name__" in test_src
        if not skip:
            a, b = self.L.span(node.test)
            text = self.L.text(a, b)
            if isinstance(node.test, ast.UnaryOp) and isinstance(node.test.op, ast.Not):
                oa, ob = self.L.span(node.test.operand)
                new = self.L.text(oa, ob)
                if isinstance(node.test.operand, (ast.BoolOp, ast.Compare)):
                    new = f"({new})"
            else:
                new = f"not ({text})"
            if "\n" not in text:
                self._add("condition_negation", node, a, b, new, "condition negated")
            self._dropped_guard(node)
        self.generic_visit(node)

    def _dropped_guard(self, node: ast.If) -> None:
        if node.orelse or len(node.body) != 1 or not isinstance(node.body[0], (ast.Return, ast.Raise)):
            return
        parent = self.parents.get(node)
        body = getattr(parent, "body", None)
        if not isinstance(body, list) or node not in body:
            return
        idx = body.index(node)
        if len(body) < 2 or idx == len(body) - 1:
            return
        a, b = self.L.line_span(node.lineno, node.end_lineno)
        self._add("dropped_guard", node, a, b, "", f"guard on line {node.lineno} removed")

    def visit_Return(self, node):  # noqa: N802  return_swap
        if isinstance(node.value, ast.Name) and self.func_stack:
            fn = self.func_stack[-1]
            names = set()
            for arg in fn.args.posonlyargs + fn.args.args + fn.args.kwonlyargs:
                names.add(arg.arg)
            for sub in ast.walk(fn):
                if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Store):
                    names.add(sub.id)
            names -= {node.value.id, "self", "cls", "_"}
            if names:
                alt = self.rng.choice(sorted(names))
                a, b = self.L.span(node.value)
                self._add("return_swap", node, a, b, alt, f"`return {node.value.id}` -> `return {alt}`")
        self.generic_visit(node)


def find_candidates(lib_root: Path, rng: random.Random) -> list[Candidate]:
    out: list[Candidate] = []
    for mod in TARGET_MODULES:
        rel = (PKG_REL / mod).as_posix()
        data = (lib_root / rel).read_bytes()
        finder = _Finder(rel, data, rng)
        tree = ast.parse(data)
        finder.visit(tree)
        out.extend(finder.out)
    # Deterministic order before the seeded shuffle.
    out.sort(key=lambda c: (c.file, c.edit.start, c.operator))
    return out


# --------------------------------------------------------------------------- #
# Applying edits and running the test suite
# --------------------------------------------------------------------------- #
def apply_edits(data: bytes, edits: list[Edit]) -> bytes:
    for e in sorted(edits, key=lambda e: e.start, reverse=True):
        assert data[e.start : e.end].decode("utf-8") == e.original, "edit no longer matches source"
        data = data[: e.start] + e.mutated.encode("utf-8") + data[e.end :]
    return data


@dataclass
class TestRun:
    exit_code: int
    failed: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    seconds: float = 0.0
    timed_out: bool = False


def run_suite(lib_root: Path, python: str) -> TestRun:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(lib_root / "src")
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONHASHSEED"] = "0"
    cmd = [
        python, "-m", "pytest", "-q", "-rfE", "--tb=no", "-p", "no:cacheprovider",
        "--ignore=tests/test_benchmarks.py", "-o", "console_output_style=classic",
    ]
    t0 = time.perf_counter()
    try:
        p = subprocess.run(cmd, cwd=lib_root, env=env, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=TEST_TIMEOUT_S)
    except subprocess.TimeoutExpired:
        return TestRun(-1, seconds=time.perf_counter() - t0, timed_out=True)
    failed, errors = [], []
    for line in p.stdout.splitlines():
        if line.startswith("FAILED "):
            failed.append(line[7:].split(" - ")[0].strip())
        elif line.startswith("ERROR "):
            errors.append(line[6:].split(" - ")[0].strip())
    return TestRun(p.returncode, sorted(set(failed)), sorted(set(errors)), time.perf_counter() - t0)


def fresh_copy(dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(VENDOR, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))


# --------------------------------------------------------------------------- #
# Main build
# --------------------------------------------------------------------------- #
def build(seed: int, count: int, bench_id: str, python: str) -> dict:
    rng = random.Random(seed)
    candidates = find_candidates(VENDOR, rng)
    order = list(range(len(candidates)))
    rng.shuffle(order)

    per_op_cap = math.ceil(count / len(OPERATORS)) + 2
    build_dir = ROOT / "benchmark" / "build" / bench_id
    sealed_dir = ROOT / "benchmark" / "sealed" / bench_id
    for d in (build_dir, sealed_dir):
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)

    scratch = Path(tempfile.mkdtemp(prefix="inject_"))
    lib = scratch / "lib"
    fresh_copy(lib)

    print(f"[inject] {len(candidates)} candidate sites; checking pristine suite...", flush=True)
    base = run_suite(lib, python)
    if base.exit_code != 0:
        raise SystemExit(f"pristine test suite does not pass: exit {base.exit_code}, "
                         f"failed={base.failed[:5]} errors={base.errors[:5]}")
    print(f"[inject] pristine suite passes ({base.seconds:.1f}s)", flush=True)

    log, selected = [], []
    used_funcs: set[tuple[str, str]] = set()
    op_counts = {op: 0 for op in OPERATORS}
    originals = {m: (VENDOR / PKG_REL / m).read_bytes() for m in TARGET_MODULES}

    # D-019: operator-stratified sampling. Each step picks an operator uniformly at random
    # (among operators that still have untried candidates and quota), then that operator's next
    # candidate in seeded-shuffle order. Counts per operator stay random, but an operator with
    # few sites (e.g. return_swap) is no longer crowded out by one with many (condition_negation).
    pools = {op: [i for i in order if candidates[i].operator == op] for op in OPERATORS}

    def next_candidate() -> int | None:
        # Boosted operators get first pick until they reach their floor (D-020).
        boosted = [op for op, floor in BOOST_FLOOR.items() if pools[op] and op_counts[op] < floor]
        if boosted:
            return pools[boosted[0]].pop(0)
        live = [op for op in OPERATORS if pools[op] and op_counts[op] < per_op_cap]
        if not live:
            return None
        return pools[rng.choice(live)].pop(0)

    while len(selected) < count:
        idx = next_candidate()
        if idx is None:
            break
        c = candidates[idx]
        entry = {"candidate": idx, "operator": c.operator, "file": c.file,
                 "function": c.function, "line": c.line}
        if (c.file, c.function) in used_funcs:
            log.append({**entry, "result": "skipped_function_already_has_bug"})
            continue
        mod = Path(c.file).name
        mutated = apply_edits(originals[mod], [c.edit])
        try:
            compile(mutated, c.file, "exec")
        except SyntaxError:
            log.append({**entry, "result": "rejected_syntax_error"})
            continue
        target = lib / c.file
        target.write_bytes(mutated)
        run = run_suite(lib, python)
        target.write_bytes(originals[mod])

        hidden = [t for t in run.failed if t.startswith("tests/")]
        doc = [t for t in run.failed if t.startswith("src/")]
        if run.timed_out:
            result = "rejected_timeout"
        elif run.errors or run.exit_code not in (0, 1):
            result = "rejected_collection_or_import_error"
        elif run.exit_code == 0:
            result = "rejected_equivalent_no_test_fails"
        elif not hidden:
            result = "rejected_only_doctests_fail"
        else:
            result = "kept"
        log.append({**entry, "result": result, "tests_failed": len(run.failed),
                    "seconds": round(run.seconds, 2)})
        print(f"[inject] {len(selected)}/{count} {c.operator:20s} {c.function:30s} -> {result}",
              flush=True)
        if result == "kept":
            used_funcs.add((c.file, c.function))
            op_counts[c.operator] += 1
            selected.append((c, hidden, doc))

    if len(selected) < count:
        print(f"[inject] WARNING: only {len(selected)} valid mutants found (wanted {count})")

    # Stable, readable ids: sorted by file and position.
    selected.sort(key=lambda s: (s[0].file, s[0].edit.start))
    bugs = []
    for n, (c, hidden, doc) in enumerate(selected, 1):
        bug_id = f"INJ-{n:03d}"
        orig_line = (VENDOR / c.file).read_text(encoding="utf-8").splitlines()[c.line - 1]
        single = apply_edits(originals[Path(c.file).name], [c.edit]).decode("utf-8")
        mut_lines = single.splitlines()
        patch = "".join(difflib.unified_diff(
            originals[Path(c.file).name].decode("utf-8").splitlines(True), single.splitlines(True),
            fromfile=f"a/{c.file}", tofile=f"b/{c.file}"))
        (sealed_dir / "single").mkdir(exist_ok=True)
        (sealed_dir / "single" / f"{bug_id}.patch").write_text(patch, encoding="utf-8", newline="\n")
        bugs.append({
            "bug_id": bug_id,
            "source": "injected",
            "operator": c.operator,
            "description": c.description,
            "file": c.file,
            "function": c.function,
            "line": c.line,
            "original": orig_line.strip(),
            "mutated": mut_lines[c.line - 1].strip() if c.line - 1 < len(mut_lines) and c.edit.mutated else "(lines removed)",
            "edit": asdict(c.edit),
            "killed_by": hidden,
            "doctest_also_fails": bool(doc),
        })

    # Combined variant: every selected bug at once.
    combined = {}
    for m in TARGET_MODULES:
        edits = [s[0].edit for s in selected if Path(s[0].file).name == m]
        combined[m] = apply_edits(originals[m], edits)
        (lib / PKG_REL / m).write_bytes(combined[m])
    combo_run = run_suite(lib, python)
    if combo_run.errors or combo_run.timed_out:
        raise SystemExit("combined variant does not import/run cleanly; try another seed")

    # Visible workspace: buggy source + docs, NO tests (D-012).
    work = build_dir / "work"
    shutil.copytree(lib / "src", work / "src", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    shutil.copytree(lib / "docs", work / "docs")
    for f in ("README.md", "LICENCE"):
        shutil.copy2(lib / f, work / f)
    (work / "tests").mkdir()
    (work / "tests" / "README.md").write_text(
        "Write your proof tests here. Each test must fail on this code and pass on correct code.\n",
        encoding="utf-8")

    manifest = {
        "benchmark_id": bench_id, "library": LIBRARY, "version": VERSION, "seed": seed,
        "generator": "benchmark/inject.py", "tier": 1,
        "candidates_total": len(candidates), "candidates_tried": sum(1 for e in log if "tests_failed" in e),
        "bugs": bugs,
        "combined_variant_failing_tests": len(combo_run.failed),
    }
    (sealed_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8", newline="\n")
    (sealed_dir / "candidate_log.json").write_text(json.dumps(log, indent=1), encoding="utf-8", newline="\n")
    shutil.rmtree(scratch, ignore_errors=True)

    summary = {
        "benchmark_id": bench_id,
        "bugs": len(bugs),
        "by_operator": {op: sum(1 for b in bugs if b["operator"] == op) for op in OPERATORS},
        "by_file": {m: sum(1 for b in bugs if b["file"].endswith(m)) for m in TARGET_MODULES},
        "rejections": {r: sum(1 for e in log if e["result"] == r) for r in sorted({e["result"] for e in log})},
        "manifest_sha256": hashlib.sha256((sealed_dir / "manifest.json").read_bytes()).hexdigest(),
    }
    # The summary deliberately contains no bug locations, so it is safe to print and commit.
    (build_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8", newline="\n")
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--count", type=int, default=20)
    ap.add_argument("--id", default=None, help="benchmark id (default humanize-4.17.0-t1-s<seed>)")
    ap.add_argument("--python", default=sys.executable, help="interpreter with pytest + freezegun")
    ap.add_argument("--list-only", action="store_true", help="print candidate counts and exit")
    args = ap.parse_args()
    if args.list_only:
        cands = find_candidates(VENDOR, random.Random(args.seed))
        print(json.dumps({op: sum(1 for c in cands if c.operator == op) for op in OPERATORS}, indent=2))
        print("total", len(cands), "functions", len({(c.file, c.function) for c in cands}))
        return
    bench_id = args.id or f"humanize-{VERSION}-t1-s{args.seed}"
    print(json.dumps(build(args.seed, args.count, bench_id, args.python), indent=2))


if __name__ == "__main__":
    main()
