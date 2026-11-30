"""Development-side tokens: what the Claude Code session that built this project used (spec 04, Token tracking).

Reads the Claude Code transcript (.jsonl) of the development session and writes results/dev_tokens.json:
per-API-call usage (deduplicated by message id), the manual compactions, and tokens per student prompt,
matched to PROMPT_LOG entries by their verbatim text. Only numbers, timestamps and entry numbers are written;
no transcript text leaves the machine (the prompts themselves are already public in PROMPT_LOG.md).

    python harness/dev_tokens.py [--transcripts DIR]
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DIR = Path.home() / ".claude" / "projects" / "C--Users-junni-Claude-Folder-Project-3-Multi-Agent-Experiment"
FIELDS = ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def human_text(o: dict) -> str | None:
    """The student's own words in a user record, or None for tool results, reminders and summaries."""
    if o.get("type") != "user" or o.get("isMeta") or o.get("isCompactSummary"):
        return None
    c = o.get("message", {}).get("content")
    parts = [c] if isinstance(c, str) else [x.get("text", "") for x in (c or []) if isinstance(x, dict) and x.get("type") == "text"]
    parts = [p for p in parts if p.strip() and not p.lstrip().startswith("<")]
    return "\n".join(parts) if parts else None


def log_prompts() -> list[tuple[int, str]]:
    text = (ROOT / "PROMPT_LOG.md").read_text(encoding="utf-8")
    out = []
    for chunk in re.split(r"\n## Entry ", text)[1:]:
        m = re.match(r"(\d+)", chunk)
        p = re.search(r"### Student prompt \(verbatim\)\n(.*?)(?:\n### |\Z)", chunk, re.S)
        if m and p:
            prompt = "\n".join(l[2:] if l.startswith("> ") else l.lstrip(">") for l in p.group(1).strip().splitlines())
            out.append((int(m.group(1)), norm(prompt)))
    return out


def match_entry(text: str, entries: list[tuple[int, str]], used: set[int]) -> int | None:
    t = norm(text)[:60]
    for n, p in entries:
        if n not in used and t and (p.startswith(t[:40]) or t.startswith(p[:40])) and len(p) >= 4:
            return n
    return None


def collect(files: list[Path]) -> dict:
    entries, used = log_prompts(), set()
    calls: dict[str, dict] = {}
    prompts: list[dict] = []
    compactions = []
    for f in files:
        for line in f.open(encoding="utf-8"):
            try:
                o = json.loads(line)
            except json.JSONDecodeError:
                continue
            if o.get("subtype") == "compact_boundary":
                compactions.append({"ts": o["timestamp"], "pre_tokens": (o.get("compactMetadata") or {}).get("preTokens"),
                                    "trigger": (o.get("compactMetadata") or {}).get("trigger")})
            h = human_text(o)
            if h is not None:
                n = match_entry(h, entries, used)
                if n is not None:
                    used.add(n)
                prompts.append({"ts": o["timestamp"], "entry": n})
            if o.get("type") == "assistant":
                m = o.get("message", {})
                u = m.get("usage") or {}
                if m.get("model", "").startswith("<") or not u:
                    continue
                c = calls.setdefault(m.get("id") or o.get("uuid"), {"ts": o["timestamp"], "model": m.get("model"),
                                                                      **{k: 0 for k in FIELDS}})
                for k in FIELDS:   # one API call is logged once per content block; keep the largest count
                    c[k] = max(c[k], u.get(k) or 0)
    calls_l = sorted(calls.values(), key=lambda c: c["ts"])
    prompts.sort(key=lambda p: p["ts"])
    for p in prompts:
        p.update(calls=0, **{k: 0 for k in FIELDS})
    i = -1
    for c in calls_l:   # each call belongs to the latest student prompt before it
        while i + 1 < len(prompts) and prompts[i + 1]["ts"] <= c["ts"]:
            i += 1
        if i >= 0:
            prompts[i]["calls"] += 1
            for k in FIELDS:
                prompts[i][k] += c[k]
    total = {k: sum(c[k] for c in calls_l) for k in FIELDS}
    series = [{"ts": c["ts"], "context": c["input_tokens"] + c["cache_read_input_tokens"] + c["cache_creation_input_tokens"],
               "output": c["output_tokens"]} for c in calls_l]
    return {"source": "Claude Code transcript of the development session (main conversation; subagents excluded)",
            "files": [f.name for f in files], "models": sorted({c["model"] for c in calls_l}),
            "calls": len(calls_l), "total": total, "compactions": sorted(compactions, key=lambda c: c["ts"]),
            "prompts": [p for p in prompts if p["calls"]], "matched_entries": sorted(used), "series": series}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--transcripts", type=Path, default=DEFAULT_DIR)
    a = ap.parse_args()
    # The development conversation is the largest transcript; the small ones are the harness's own
    # one-line runner sign-in checks ("Reply with exactly: ok"), which are experiment overhead, not development.
    files = sorted(a.transcripts.glob("*.jsonl"), key=lambda f: f.stat().st_size)[-1:]
    if not files:
        print(f"no transcripts in {a.transcripts}")
        return 1
    data = collect(files)
    out = ROOT / "results" / "dev_tokens.json"
    out.write_text(json.dumps(data, indent=1), encoding="utf-8")
    t = data["total"]
    print(f"{data['calls']} calls, {len(data['compactions'])} compactions, {len(data['prompts'])} prompts "
          f"({len(data['matched_entries'])} matched to PROMPT_LOG); output {t['output_tokens']:,}, "
          f"cache reads {t['cache_read_input_tokens']:,} -> {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
