# CLAUDE.md — Project rules for Claude

Project: **Proof-Backed Bug Hunt**, a multi-agent bug-hunting system evaluated on planted bugs.
Student: Marcus Hollimon. Course: Project 3, Option 2 (multi-agent pipeline).

## Read these first (in order)
1. `specs/STATUS.md`: where we are, what is next. **Always read this after a compact or a clear.**
2. `specs/00-overview.md`: the problem, why multi-agent, success criteria.
3. The spec for whatever phase `STATUS.md` says is current.

## Non-negotiable rules
1. **Log every exchange** in `PROMPT_LOG.md`: the student prompt **verbatim**, what Claude did, a summary of the response, and any student decision under "Student decisions (recorded as student contribution)". Next entry number, today's date, phase. Do this every turn, before committing.
2. **Specs are the source of truth.** If code and spec disagree, stop and ask, or update the spec first and record why in `specs/DECISIONS.md`.
3. **Every design decision goes in `specs/DECISIONS.md`**: who made it (student or Claude), date, options considered, reason.
4. **No AI judgment in grading.** Grading is done by scripts against the hidden answer key (see `specs/03-grading.md`). Never hand-edit results.
5. **Agents never see the answer key or the held-out tests.** Any code path that could leak them is a bug.
6. **Raw run data is append-only.** Never delete or overwrite a run in `runs/`; a bad run is marked `"status": "invalid"` with a reason.
7. **Record tokens** for every agent call (see `specs/04-experiment.md`).
8. Commit after each meaningful step with a clear message. Do not push without the student's OK in that turn, except for routine log or spec updates the student has already asked for.

## Compaction protocol (the student prefers compacting to clearing)
Before a compact (when the student says "prepare to compact", or context is getting long):
1. Update `specs/STATUS.md`: current phase, what was done, what is next, open questions, files touched.
2. Make sure `PROMPT_LOG.md` is up to date.
3. Commit.
After a compact: re-read `CLAUDE.md`, then `specs/STATUS.md`, then continue.

**Standing order (student, 2026-11-29, PROMPT_LOG 014):** Claude writes its own `/compact` text whenever it judges the moment suitable (end of a phase or big task, long context), without being asked. Do steps 1–3 above first, then give a ready-to-paste `/compact <instructions>` line.

Pipeline agents follow the same idea (see `specs/01-agents.md`, "State files"): each long-running agent keeps a small notes file, so it can survive auto-compaction.

## Environment notes (Windows)
- Git: `C:\Program Files\Git\cmd\git.exe` (may not be on PATH in old shells).
- Python: `%LOCALAPPDATA%\Programs\Python\Python313\python.exe` (3.13).
- Node.js 26 LTS: `C:\Program Files\nodejs\node.exe`, `npm.cmd` (for the React site in `site/`).
- Shell: PowerShell 5.1 (no `&&`; use `;` or `if ($?) { }`).
