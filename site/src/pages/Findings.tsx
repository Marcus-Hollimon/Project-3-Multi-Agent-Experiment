import { useEffect, useMemo, useState } from "react";
import { Chip, Code, Loading, PageHead, Section } from "../components/ui";
import { benchLabel, Finding, Results, ROLES, sysLabel, SYSTEM_ORDER, useData, VERDICT_COLOR } from "../data";

const status = (s: string | null) =>
  !s ? "not run" : s === "pass" ? "passes" : s.startsWith("fail") ? `fails (${s.split(":")[1] ?? ""})` : s;

function Story({ f }: { f: Finding & Record<string, unknown> }) {
  const [step, setStep] = useState(0);
  useEffect(() => {
    const t = setInterval(() => setStep((s) => (s + 1) % 8), 1600);
    return () => clearInterval(t);
  }, []);
  const steps = [
    { role: "hunter", text: <>A <b>{f.bug_class}</b> hunter flags <code>{f.function}</code>: {f.description}</> },
    { role: "triager", text: <>The triager keeps it{Array.isArray(f.merged_from) && f.merged_from.length > 1 ? `, merging ${f.merged_from.length} duplicate reports` : ""}.</> },
    { role: "prover", text: <>The prover writes a test: {String(f.proof_claim ?? "")}</> },
    { role: "check", text: <>Code re-runs it on a fresh buggy copy: <b>{String(f.orchestrator_check)}</b>.</> },
    { role: "skeptic", text: <>The skeptic approves: {String(f.skeptic_reason ?? "")}</> },
    { role: "grader", text: <>Grader, buggy code: test <b>{status(f.buggy)}</b>.</> },
    { role: "grader", text: <>Grader, original code: test <b>{status(f.original)}</b>.</> },
    { role: "grader", text: <>Single-bug versions: it fails only on <b>{(f.fails_on_bugs ?? []).join(", ")}</b> → <Chip color="#2fb37a">TRUE POSITIVE</Chip></> },
  ];
  return (
    <div className="story">
      {steps.map((s, i) => (
        <div key={i} className={`story-step${i <= step ? " on" : ""}`} onClick={() => setStep(i)}>
          <div className="story-icon" style={{ background: ROLES[s.role].color + "33" }}>{ROLES[s.role].icon}</div>
          <div><b>{ROLES[s.role].label}</b><br /><span className="small">{s.text}</span></div>
        </div>
      ))}
    </div>
  );
}

function Card({ f }: { f: Finding }) {
  const [open, setOpen] = useState(false);
  const v = f.verdict ?? "NOT_TESTED";
  return (
    <div className="finding">
      <div className="finding-head" onClick={() => setOpen(!open)}>
        <strong>{open ? "▾" : "▸"} <code>{f.function}</code></strong>
        <Chip color={VERDICT_COLOR[v] ?? "#888"}>{v.replace(/_/g, " ").toLowerCase()}</Chip>
        <Chip color="#7d8796">{f.state}</Chip>
        {f.possible_preexisting && <Chip color="#a77bd9">possible pre-existing</Chip>}
        <span className="small muted">{sysLabel(f.system)} · {f.id}</span>
      </div>
      <p className="small" style={{ margin: "6px 0 0" }}>{f.description}</p>
      {open && (
        <>
          <div className="checks">
            <span className="check">Buggy code: <b>{status(f.buggy)}</b></span>
            <span className="check">Original: <b>{status(f.original)}</b></span>
            <span className="check">Fails on single bugs: <b>{f.fails_on_bugs?.length ? f.fails_on_bugs.join(", ") : "none"}</b></span>
            {f.skeptic && <span className="check">Skeptic: <b>{f.skeptic}</b></span>}
          </div>
          <p className="small"><b>File:</b> <code>{f.file}{f.line ? `:${f.line}` : ""}</code>
            {f.contract_citation && <><br /><b>Documented contract:</b> {f.contract_citation}</>}
            {f.expected && <><br /><b>Expected:</b> {f.expected} · <b>Actual:</b> {f.actual}</>}
            {(f.reason || f.pipeline_reason) && <><br /><b>Why:</b> {f.reason ?? f.pipeline_reason}</>}
            <br /><b>Run:</b> <a href={`https://github.com/Marcus-Hollimon/Project-3-Multi-Agent-Experiment/tree/main/runs/${f.run}`}>{f.run}</a></p>
          {f.test_code ? <Code>{f.test_code}</Code> : <p className="small muted">No test file (nothing to run).</p>}
        </>
      )}
    </div>
  );
}

export default function Findings() {
  const all = useData<Finding[]>("findings");
  const r = useData<Results>("results");
  const [bench, setBench] = useState("official");
  const [sys, setSys] = useState("all");
  const [verdict, setVerdict] = useState("all");
  const [q, setQ] = useState("");
  const [limit, setLimit] = useState(40);
  const list = useMemo(() => (all ?? []).filter((f) =>
    (bench === "all" || (bench === "official" ? f.official : f.benchmark === bench))
    && (sys === "all" || f.system === sys) && (verdict === "all" || (f.verdict ?? "NOT_TESTED") === verdict)
    && (!q || `${f.function} ${f.file} ${f.description} ${f.id}`.toLowerCase().includes(q.toLowerCase()))), [all, bench, sys, verdict, q]);
  if (!all || !r) return <Loading />;
  const benches = [...new Set(all.map((f) => f.benchmark))];
  const systems = SYSTEM_ORDER.filter((s) => all.some((f) => f.system === s));
  const verdicts = [...new Set(all.map((f) => f.verdict ?? "NOT_TESTED"))].sort();
  return (
    <>
      <PageHead title="Findings explorer" lede={`Every finding from every run (${all.length} in total), with its test code and what happened when the grader ran it.`} />
      {r.featured && (
        <Section title="The story of one bug" takeaway="One real finding from an official team run, step by step. Click a step to jump to it.">
          <Story f={r.featured as Finding & Record<string, unknown>} />
        </Section>
      )}
      <Section title={`${list.length} findings`} takeaway="Click a finding to see its test and every check.">
        <div className="filters">
          <select value={bench} onChange={(e) => setBench(e.target.value)} aria-label="Benchmark">
            <option value="official">Official benchmarks</option>
            <option value="all">All, including dev</option>
            {benches.map((b) => <option key={b} value={b}>{benchLabel(b)}</option>)}
          </select>
          <select value={sys} onChange={(e) => setSys(e.target.value)} aria-label="System">
            <option value="all">All systems</option>
            {systems.map((s) => <option key={s} value={s}>{sysLabel(s)}</option>)}
          </select>
          <select value={verdict} onChange={(e) => setVerdict(e.target.value)} aria-label="Verdict">
            <option value="all">All verdicts</option>
            {verdicts.map((v) => <option key={v} value={v}>{v.replace(/_/g, " ").toLowerCase()}</option>)}
          </select>
          <input placeholder="Search function, file, text…" value={q} onChange={(e) => setQ(e.target.value)} />
        </div>
        {list.slice(0, limit).map((f) => <Card key={`${f.run}/${f.id}`} f={f} />)}
        {list.length > limit && <button className="link-btn" onClick={() => setLimit(limit + 40)}>Show more ({list.length - limit} left)</button>}
      </Section>
    </>
  );
}
