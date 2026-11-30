import { Bar, BarChart, Cell, Pie, PieChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { axis, grid, tooltipStyle } from "../components/charts";
import { Code, Loading, More, PageHead, Section, Stat, Stats } from "../components/ui";
import { benchLabel, SYSTEM_ORDER, SYSTEMS, sysColor, useData } from "../data";

type Variant = { benchmark_id: string; bugs: number; by_operator?: Record<string, number>; by_file: Record<string, number>;
  rejections?: Record<string, number>; manifest_sha256: string; fix_years?: string[]; answer_key?: KeyRow[] };
type KeyRow = { bug_id: string; source: string; file: string; function: string; line?: number; kind: string;
  original?: string; mutated?: string; upstream_commit?: string; fix_date?: string; changed_lines?: number;
  killing_tests: number; found_by: Record<string, number>; runs: Record<string, number> };
type Bench = { seal_txt: string; seal_commit: string[] | null; first_run_commit: string[] | null; variants: Variant[];
  reveal_commit?: string[] | null; seal_verify?: { ok: boolean; output: string } };

const UPSTREAM = "https://github.com/python-humanize/humanize/commit/";

/** The revealed answer key: each planted bug, and in how many official runs each system proved it. */
function AnswerKey({ rows }: { rows: KeyRow[] }) {
  const systems = SYSTEM_ORDER.filter((s) => rows[0] && rows[0].runs[s]);
  const never = rows.filter((r) => !Object.keys(r.found_by).length).length;
  return (
    <>
      <h3>The answer key, revealed</h3>
      <p className="small muted">Cells: official runs that proved the bug / runs. {never} of {rows.length} bugs were never proven by any system.
        The no-prover ablation proves nothing, so it has no column.</p>
      <div className="table-wrap">
        <table className="table key-table">
          <thead><tr><th>Bug</th><th>Where</th><th>What changed</th>
            {systems.map((s) => <th key={s} title={SYSTEMS[s]?.label ?? s} style={{ color: sysColor(s) }}>{SYSTEMS[s]?.short ?? s}</th>)}</tr></thead>
          <tbody>
            {rows.map((r) => (
              <tr key={r.bug_id}>
                <td><b>{r.bug_id}</b></td>
                <td><code>{r.file.replace("src/humanize/", "")}</code><br /><span className="small">{r.function}{r.line ? ` · line ${r.line}` : ""}</span></td>
                <td>
                  <details>
                    <summary>{r.kind.replace(/_/g, " ")}</summary>
                    {r.source === "injected" ? (
                      <div className="small"><div className="cmd">- {r.original}{"\n"}+ {r.mutated}</div>
                        Caught by {r.killing_tests} hidden library test{r.killing_tests === 1 ? "" : "s"}.</div>
                    ) : (
                      <div className="small">Fix <a href={UPSTREAM + r.upstream_commit}>{r.upstream_commit?.slice(0, 7)}</a> ({r.fix_date}),
                        {" "}{r.changed_lines} source lines undone. Oracle: {r.killing_tests} test{r.killing_tests === 1 ? "" : "s"} from the fix.</div>
                    )}
                  </details>
                </td>
                {systems.map((s) => {
                  const k = r.found_by[s] ?? 0, n = r.runs[s];
                  return <td key={s} className="key-cell" style={{ background: k ? sysColor(s) : "transparent",
                    opacity: k ? 0.35 + 0.65 * (k / n) : 1, color: k ? "#fff" : "var(--muted)" }}>{k}/{n}</td>;
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}
const COLORS = ["#4f7cff", "#f08c2e", "#22a699", "#9b6bff", "#e0525a", "#f2a93b", "#3aa0d8"];

export default function Benchmark() {
  const b = useData<Bench>("benchmark");
  const meta = useData<{ repo: string }>("meta");
  if (!b) return <Loading />;
  const order = (v: Variant) => (v.benchmark_id.includes("t1") ? 0 : v.benchmark_id.includes("hist") ? 1 : 2);
  const vs = [...b.variants].sort((x, y) => order(x) - order(y));
  const sealT = b.seal_commit?.[1], runT = b.first_run_commit?.[1];
  const before = sealT && runT ? new Date(sealT) < new Date(runT) : null;
  const minutes = sealT && runT ? Math.round((+new Date(runT) - +new Date(sealT)) / 60000) : null;
  return (
    <>
      <PageHead title="The benchmark: bugs with a hidden answer key"
        lede="We plant bugs in humanize 4.17.0, a real Python library (~1.7k lines). Agents see only the buggy code and the docs. The original code, the bug list and the library's own tests stay hidden." />
      <Section title="Did we rig the test? The answer key was sealed first"
        takeaway={before ? `The seal (a hash of every answer-key file) was committed ${minutes} minutes before the first agent run was committed, and can be re-checked by anyone.` : "Seal and run commit times are below."}>
        <Stats>
          <Stat value={sealT ? sealT.replace("T", " ").slice(0, 16) : "—"} label="Seal committed" color="#2fb37a"
            sub={b.seal_commit && meta ? <a href={`${meta.repo}/commit/${b.seal_commit[0]}`}>{b.seal_commit[0].slice(0, 7)}</a> : null} />
          <Stat value={runT ? runT.replace("T", " ").slice(0, 16) : "—"} label="First agent run committed"
            sub={b.first_run_commit && meta ? <a href={`${meta.repo}/commit/${b.first_run_commit[0]}`}>{b.first_run_commit[0].slice(0, 7)}</a> : null} />
        </Stats>
        <More label="Show benchmark/SEAL.txt"><Code>{b.seal_txt}</Code></More>
        {b.reveal_commit && meta ? (
          <>
            <p className="small">
              <b>Revealed</b> {b.reveal_commit[1].replace("T", " ").slice(0, 16)} in{" "}
              <a href={`${meta.repo}/commit/${b.reveal_commit[0]}`}>{b.reveal_commit[0].slice(0, 7)}</a>: the answer keys
              (<code>benchmark/sealed/</code>), the builds the agents saw (<code>benchmark/build/</code>) and the grader self-checks
              (<code>runs/_checks/oracle-*</code>) are now in the repository.{" "}
              {b.seal_verify && (b.seal_verify.ok ? <span style={{ color: "#2fb37a", fontWeight: 600 }}>The seal re-checks: every hash matches.</span>
                : <span style={{ color: "#e0525a", fontWeight: 600 }}>The seal check failed.</span>)}
            </p>
            {b.seal_verify && <More label="Show the seal check output"><Code>{b.seal_verify.output}</Code></More>}
          </>
        ) : null}
        <p className="small muted">Verify it yourself: clone the repository and run <code>python benchmark/seal.py --verify</code>.</p>
      </Section>
      {vs.map((v) => {
        const ops = Object.entries(v.by_operator ?? {}).map(([k, n]) => ({ name: k.replace(/_/g, " "), n }));
        const files = Object.entries(v.by_file).filter(([, n]) => n > 0).map(([k, n]) => ({ name: k, n }));
        return (
          <Section key={v.benchmark_id} title={`${benchLabel(v.benchmark_id)} · ${v.bugs} bugs`}
            takeaway={v.benchmark_id.includes("hist")
              ? "Real bugs: the source part of humanize's own past bug fixes, undone on 4.17.0. Their fix's own test is the hidden oracle."
              : v.benchmark_id.includes("dev") ? "A small fixture used only to develop prompts and the harness. Its results are never reported as official."
              : "One-token mutations (operators, constants, conditions), each kept only if a hidden library test catches it. Seed fixed by a date rule before building."}>
            <div className="grid2">
              {ops.length > 0 && (
                <div>
                  <h3>By kind of mutation</h3>
                  <ResponsiveContainer width="100%" height={220}>
                    <BarChart data={ops} layout="vertical" margin={{ left: 40, right: 10 }}>
                      {grid}
                      <XAxis type="number" tick={axis} allowDecimals={false} />
                      <YAxis type="category" dataKey="name" tick={axis} width={120} />
                      <Tooltip {...tooltipStyle} />
                      <Bar dataKey="n" name="bugs" fill="#4f7cff" radius={[0, 6, 6, 0]} isAnimationActive={false} />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              )}
              <div>
                <h3>By module</h3>
                <ResponsiveContainer width="100%" height={220}>
                  <PieChart>
                    <Pie data={files} dataKey="n" nameKey="name" innerRadius={50} outerRadius={85} label={(e) => `${e.name} (${e.n})`} isAnimationActive={false}>
                      {files.map((f, i) => <Cell key={f.name} fill={COLORS[i % COLORS.length]} />)}
                    </Pie>
                    <Tooltip {...tooltipStyle} />
                  </PieChart>
                </ResponsiveContainer>
              </div>
            </div>
            {v.answer_key && <AnswerKey rows={v.answer_key} />}
            <p className="small muted">Manifest sha256 <span className="badge">{v.manifest_sha256}</span></p>
          </Section>
        );
      })}
    </>
  );
}
