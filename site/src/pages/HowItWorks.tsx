import { useState } from "react";
import { Code, Loading, More, PageHead, Section, Toggle } from "../components/ui";
import { ROLES, useData } from "../data";

type Agents = { prompts: Record<string, Record<string, string>>; schemas: Record<string, string> };

const NODES: { role: string; x: number; y: number; text: string; schema?: string; job: string }[] = [
  { role: "cartographer", x: 10, y: 70, text: "Map", schema: "map",
    job: "Reads the docs and writes a map of what each public function promises. It must quote written text, never the code's behavior." },
  { role: "hunter", x: 150, y: 70, text: "8 hunters", schema: "candidates",
    job: "Four specialists (boundaries, logic, errors & None, state & data) × two shards of modules, in parallel. Each reports up to 8 candidates with the documented behavior they violate. (Most recorded v2 runs also had one generalist per shard, D-041; v3 uses only the generalist.)" },
  { role: "triager", x: 290, y: 70, text: "Triage", schema: "triaged",
    job: "Merges duplicates, drops claims without a documented contract, keeps at most 20, ranked." },
  { role: "prover", x: 430, y: 70, text: "Prover", schema: "proof",
    job: "Writes a pytest test that must fail on the current code because of the bug, citing the doc line it encodes." },
  { role: "check", x: 570, y: 10, text: "Pre-check",
    job: "Code, not an agent: re-runs the test on a fresh copy of the buggy code. A test that doesn't fail goes back to the prover." },
  { role: "skeptic", x: 570, y: 130, text: "Skeptic", schema: "verdict",
    job: "A separate agent tries to reject the proof: is the expectation really documented? Does it fail for the claimed reason? Up to 2 rejections, each sent back to the prover." },
  { role: "reporter", x: 710, y: 70, text: "Report",
    job: "Code: assembles proven / rejected / unproven findings from the recorded facts." },
  { role: "grader", x: 850, y: 70, text: "Grader",
    job: "Code, after the run: each proof must fail on the buggy code, pass on the original, and is matched to a planted bug by running it on single-bug versions. No AI." },
];

export default function HowItWorks() {
  const a = useData<Agents>("agents");
  const [sel, setSel] = useState("hunter");
  const [ver, setVer] = useState("");
  const node = NODES.find((n) => n.role === sel)!;
  const versions = a ? Object.keys(a.prompts[sel] ?? {}).sort() : [];
  const v = versions.includes(ver) ? ver : versions[versions.length - 1];
  return (
    <>
      <PageHead title="How it works"
        lede="Eight agent roles coordinated by plain Python code. Click a box to see that role's job, its exact prompt (every version) and the output format it must follow." />
      <Section title="The pipeline" takeaway="Rounded boxes are AI agents; square grey boxes are code.">
        <svg className="pipeline" viewBox="0 0 960 200" role="img" aria-label="Pipeline diagram">
          <defs>
            <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
              <path d="M0,0 L10,5 L0,10 z" fill="var(--muted)" />
            </marker>
          </defs>
          {[[110, 100, 150, 100], [250, 100, 290, 100], [390, 100, 430, 100], [530, 90, 570, 45], [670, 45, 670, 125],
            [570, 155, 530, 115], [670, 160, 710, 110], [810, 100, 850, 100]].map(([x1, y1, x2, y2], i) => (
            <line key={i} x1={x1} y1={y1} x2={x2} y2={y2} stroke="var(--muted)" strokeWidth={1.5} markerEnd="url(#arr)" />
          ))}
          <text x={600} y={105} fontSize={10} fill="var(--muted)">reject → retry</text>
          {NODES.map((n) => {
            const r = ROLES[n.role];
            return (
              <g key={n.role} className={`node${sel === n.role ? " sel" : ""}`} tabIndex={0} role="button"
                aria-label={r.label} onClick={() => setSel(n.role)} onKeyDown={(e) => e.key === "Enter" && setSel(n.role)}>
                <rect x={n.x} y={n.y} width={100} height={60} rx={r.kind === "agent" ? 14 : 2}
                  fill={r.color + "26"} stroke={r.color} strokeWidth={sel === n.role ? 3 : 1.5} />
                <text x={n.x + 50} y={n.y + 26} textAnchor="middle" fontSize={18}>{r.icon}</text>
                <text x={n.x + 50} y={n.y + 47} textAnchor="middle" fontSize={13} fill="var(--text)" fontWeight={600}>{n.text}</text>
              </g>
            );
          })}
        </svg>
      </Section>
      <Section title={`${ROLES[sel].icon} ${ROLES[sel].label}`} takeaway={node.job}>
        {!a ? <Loading /> : versions.length > 0 ? (
          <>
            <Toggle value={v} onChange={setVer} options={versions.map((x) => ({ value: x, label: `prompt ${x}` }))} />
            <Code>{a.prompts[sel][v]}</Code>
          </>
        ) : <p className="muted small">This step is code, not an agent, so it has no prompt. Source: <code>harness/{sel === "grader" ? "grade.py" : "orchestrate.py"}</code>.</p>}
        {a && node.schema && (
          <More label={`Output format: agents/schemas/${node.schema}.json`}><Code>{a.schemas[node.schema]}</Code></More>
        )}
      </Section>
      <Section title="🧍 The single-agent baseline" takeaway="One agent gets the whole task, the same model, tools and sandbox, the same docs-first guidance and the same code pre-check, with a budget equal to the team's mean cost.">
        {a && <More label="Show its prompt (latest version)"><Code>{a.prompts.single[Object.keys(a.prompts.single).sort().pop()!]}</Code></More>}
      </Section>
      <Section title="Guard rails every agent runs under" takeaway="So a skeptic can trust what the agents could and couldn't see.">
        <ul>
          <li>Each agent works in a fresh copy of the buggy code outside the repository, leak-checked before it starts.</li>
          <li>A hook confines every tool call to that copy, blocks installs, network and git, and logs every call (<code>tool_log.jsonl</code> in each run).</li>
          <li>Agents never see the library's own tests or the answer key.</li>
          <li>Every agent's output must match its JSON schema; one repair attempt is allowed.</li>
          <li>Each long-running agent keeps a <code>NOTES.md</code> that survives auto-compaction at 300k tokens.</li>
        </ul>
      </Section>
    </>
  );
}
