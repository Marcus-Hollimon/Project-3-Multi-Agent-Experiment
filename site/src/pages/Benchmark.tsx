import { Bar, BarChart, Cell, Pie, PieChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { axis, grid, tooltipStyle } from "../components/charts";
import { Code, Loading, More, PageHead, Section, Stat, Stats } from "../components/ui";
import { benchLabel, useData } from "../data";

type Variant = { benchmark_id: string; bugs: number; by_operator?: Record<string, number>; by_file: Record<string, number>;
  rejections?: Record<string, number>; manifest_sha256: string; fix_years?: string[] };
type Bench = { seal_txt: string; seal_commit: string[] | null; first_run_commit: string[] | null; variants: Variant[] };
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
        <p className="small muted">Verify: <code>python benchmark/seal.py --verify</code> recomputes every hash once the sealed folders are published.</p>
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
            <p className="small muted">Manifest sha256 <span className="badge">{v.manifest_sha256}</span></p>
          </Section>
        );
      })}
    </>
  );
}
