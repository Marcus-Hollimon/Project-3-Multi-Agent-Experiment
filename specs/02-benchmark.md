# 02 — Benchmark: What Gets Bug-Hunted

## Target libraries
**Primary:** one small, real, well-tested, pure-Python open-source library. Chosen in Phase 2 using these criteria:
- Pure Python, no compiled parts; installs and tests run on Windows.
- Roughly 500–5,000 lines of source code: big enough to be real, small enough to read.
- Strong existing test suite (we need it to validate injected bugs).
- Clear docstrings or documentation (agents need documented contracts to cite).
- Git history with identifiable bug-fix commits that include a regression test.
- A permissive license (MIT, BSD or Apache) so we can redistribute modified copies.

**Secondary (optional, Phase 6):** a second library, to show the results are not specific to one codebase.

Candidates to evaluate: `humanize`, `python-slugify`, `tabulate`, `more-itertools`, `toolz`, `inflect`, `boltons` (one module).
The choice and its reasons go in `DECISIONS.md`.

### Survey results (2026-11-29)
Measured from each repo's default branch. "Source lines" excludes tests, docs and build files. "Fix commits with tests" = commits whose message mentions "fix" and that touch a test file (candidates for historical bugs).

| Library | Latest tag | Source lines | Test lines | Fix commits (with tests) | License | Test suite on Windows |
|---|---|---|---|---|---|---|
| **humanize** | 4.17.0 | 1,737 | 1,969 | 202 (65) | MIT | **732 passed in 2.7 s** (benchmark tests need an extra plugin; ignored) |
| python-tabulate | v0.10.0 | 3,130 | 6,078 | 241 (108) | MIT | 306 passed in 4.9 s |
| toolz | 1.2.0 | 3,988 | 3,141 | 150 (45) | BSD | not run |
| inflect | v7.6.0 | 4,157 | 2,650 | 165 (66) | MIT | not run |
| more-itertools | v11.2.1 | 7,290 | 9,258 | 406 (111) | MIT | not run (too big) |
| python-slugify | v9.2.0 | 993 | 1,303 | 29 (10) | MIT | not run (too few historical fixes) |

**Pick: `humanize` primary, `python-tabulate` secondary** (D-009).

## The three bug sources

### Source 1: Real historical bugs
1. Find commits in the library's history whose message or linked issue says "fix" and that **add or change a test**.
2. Undo the source part of the fix on top of the pinned version (the "historical bug").
3. The test added by the fix is the bug's **held-out oracle test**: it must fail with the fix undone and pass with it in place. If not, discard the bug.
4. Keep only bugs the reverse-patch applies to cleanly. Target: 3–8 bugs.

**Implementation and result (2026-11-29, D-021):** `benchmark/historical.py --repo <humanize clone>`.
- Candidates: non-merge commits reachable from tag 4.17.0 whose message says "fix" or "bug" and that change both `humanize/*.py` and `tests/*.py`. That gave 31 commits.
- Only the source part of each fix is reverse-applied (`git apply -R`, exact context first, then `-C2`/`-C1`). Fixes over 40 changed lines are rejected as refactors, not bugs.
- **Oracle rule:** after the revert, a test **in a test file the fix commit itself touched** must fail. A failure anywhere else doesn't count.
- Kept bugs are combined newest first, one bug per function, into a **separate variant `humanize-4.17.0-hist`**. Injected and historical bugs aren't mixed, so results can be reported per source and the historical set doubles as difficulty tier 3.

| Outcome | Count |
|---|---|
| Kept | **8** (all fixed in 2026: Feb, Jun, Aug, 4 in Sep, Nov) |
| Fix doesn't apply to 4.17.0 (code has changed since) | 18 (mostly 2013–2023) |
| Fix too large (> 40 lines) | 5 |

Each kept bug changes 1–19 lines in 1–2 functions and has 1–6 oracle tests. None is caught by a visible docstring example. Combined, 25 hidden tests fail.

**Leak checks:** the visible `docs/` has no changelog or release notes, and the agents' workspace has no git history, so no fix description is visible.
**Memorization:** every kept fix is from 2026, and several are newer than the agents' model. Results are split by fix date versus the model's training cutoff, so a skeptic can see whether bugs the model could have seen during training are found more often.

### Source 2: Injected bugs (deterministic mutation script)
`benchmark/inject.py --seed <N>` applies small changes using Python's AST. **No AI is involved.**

| Operator | Example |
|---|---|
| Comparison boundary | `<` → `<=`, `>=` → `>` |
| Arithmetic off-by-one | `n` → `n - 1`, `len(x)` → `len(x) + 1` in index/slice positions |
| Boolean operator swap | `and` → `or` |
| Condition negation | `if x:` → `if not x:` |
| Dropped guard | delete an `if x is None: return ...` block |
| Wrong constant | `0` → `1`, `""` → `" "`, `True` → `False` in return or default positions |
| Return value swap | `return a` → `return b` (another local variable of the same type) |

**Validity filter, applied automatically:** a mutant is kept only if
- the library's **own test suite fails** on it (proving it changes real behavior, so it is not an "equivalent mutant"), and
- that failure is not an import or syntax error, and
- **at least one test in the hidden `tests/` folder fails** (D-017). humanize's docstring examples also run as tests (`--doctest-modules`), and docstrings are visible to agents, so a bug caught *only* by a docstring example would be found just by running the examples. Whether a docstring example also catches it is recorded per bug (`doctest_also_fails`) so results can be split by it.

Implementation: `benchmark/inject.py` (self-tests in `benchmark/test_inject.py`). Every candidate tried and the reason it was kept or rejected is written to `sealed/<id>/candidate_log.json`. A location-free `build/<id>/summary.json` (counts per operator, rejection reasons, manifest hash) is safe to print.

Size limit found while building: humanize has only 37 functions, 25 with mutation sites, so one-bug-per-function caps a humanize variant near 20–25 bugs.

**Layout:** bugs are spread so that each function has **at most one** planted bug, which makes matching unambiguous.

**Bug-type balance (D-020):** counts per type are random, but sampling picks a *type* uniformly first, then a site of that type, so types with few sites aren't crowded out. `benchmark/operator_spread.py` builds several seeds and flags any type that is consistently low (under 2 bugs in most seeds); a flagged type gets first pick up to a floor (`BOOST_FLOOR` in `inject.py`). Results are in `benchmark/spread.json`.
Target: 15–25 injected bugs per variant.

**Iteration 2 benchmark (D-040, 2026-12-02):** `humanize-4.17.0-t1-s20261202`, a second tier-1 build (20 bugs, same generator and rules, seed = build date). Sealed before any run; key and build are git-ignored until its reveal.

### Source 3: Clean controls
**Built and run 2026-11-30 (D-039):** `benchmark/control.py` writes `benchmark/build/humanize-4.17.0-control/work`; the grader treats any `-control` id as having no bugs. Three team runs; results in `specs/RESULTS.md`.
- The **unmodified** pinned library is run through the full pipeline as its own run.
- Every "proven" bug reported there is either a **false alarm** (most likely) or a **real, previously unknown upstream bug**. The grader can't tell these apart automatically. They are reviewed by hand and the outcome is recorded, never silently dropped.

## Difficulty ladder (if the benchmark turns out too easy)
Student note (PROMPT_LOG 012): "if it's too easy for these powerful models, we can up the difficulty."
"Too easy" is defined in advance: **v1 recall on injected bugs ≥ 0.9 with the single-agent baseline also ≥ 0.8**, because then the benchmark can't separate the systems. If that happens, move up one rung and rebuild (a new seed and a new seal, old results kept):
1. **Tier 1 (default):** the single-token operators above.
2. **Tier 2, subtler:** mutate only functions whose docstring doesn't spell out the exact boundary; remove the comment line next to the mutated line; prefer operators that change rare inputs (e.g. boundaries above 1e6, negative numbers, plural edge cases).
3. **Tier 3, semantic:** historical bugs only, plus two-site mutants (two coordinated edits in one function that only fail together), plus a larger library (tabulate).
4. **Tier 4, scale:** both libraries at once, so hunters must find bugs in ~5k lines without a hint of where.
Each tier is a separate benchmark id; the site shows recall per tier, so "how hard does it have to get before the agents fail" becomes a result rather than a weakness.

## What agents see vs what is hidden
| Visible to agents (`work/`) | Hidden (`benchmark/sealed/`, never mounted into agent workspaces) |
|---|---|
| Library source with bugs planted | The original source |
| README, docstrings, docs | **The library's own test suite** (otherwise hunters would just run it) |
| A blank `tests/` folder for proofs | Answer key `manifest.json` |
| | Historical-bug oracle tests |
| | Single-bug versions (original + exactly one bug) |

## Answer key format (`benchmark/sealed/manifest.json`)
```json
{
  "library": "name", "version": "x.y.z", "seed": 1234,
  "bugs": [
    {
      "bug_id": "INJ-007",
      "source": "injected",          // injected | historical
      "operator": "comparison_boundary",
      "file": "pkg/module.py", "function": "fmt_number", "line": 88,
      "original": "if n < 1000:", "mutated": "if n <= 1000:",
      "killed_by": ["tests/test_number.py::test_thousands"]
    }
  ]
}
```

## Sealing (commit-reveal, so a skeptic can trust we didn't change the key afterwards)
1. Build the benchmark. Compute the `sha256` of `manifest.json` and of the sealed folder's archive.
2. **Commit only the hashes** (`benchmark/SEAL.txt`) to the public repo **before any agent run**.
3. Keep the sealed folder out of the agents' reach during runs.
4. After the final run, commit the sealed folder. Anyone can recompute the hashes and check them against the earlier commit's timestamp.

**Implementation (D-023):** `benchmark/seal.py` writes `benchmark/SEAL.txt` with three hashes per benchmark id: the manifest, the sealed folder's tree hash, and the agents' `work/` folder's tree hash. A tree hash is the sha256 of one `<file sha256>  <relative path>` line per file, sorted by path, so it doesn't depend on OS, timestamps or archive format. `seal.py --verify` recomputes everything. Self-tests are in `benchmark/test_seal.py`. At the reveal, both `sealed/` and `build/` are committed. Both are also reproducible: rerun `inject.py` with the same seed, or `historical.py` against tag 4.17.0.

**Benchmarks sealed:** `humanize-dev` (seed 0, 3 bugs, dev fixture for building prompts and the harness; its results are never reported), `humanize-4.17.0-t1-s20261129` (official tier 1, seed fixed by date rule, D-022), and `humanize-4.17.0-hist` (8 historical bugs, tier 3).

**Revealed (2026-11-29, commit afb0e6f, PROMPT_LOG 030):** after all official runs, `benchmark/sealed/`, `benchmark/build/` and the grader self-checks `runs/_checks/oracle-*` were committed. `seal.py --verify` passed on the working copy and on a fresh clone of the commit, so the committed bytes match the hashes in `SEAL.txt` (commit 9a6aa8a, before the first agent run). The site's Benchmark page shows the answer key and re-runs the check when its data is built (D-036).

Practical note: the agents run locally, so "hidden" means not in their workspace and blocked by tool permissions. The public repo history is a separate concern, handled by commit-reveal.
