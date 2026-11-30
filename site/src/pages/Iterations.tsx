import { Bar, BarChart, Legend as RLegend, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { axis, grid, tooltipStyle } from "../components/charts";
import { Loading, Md, More, PageHead, Section } from "../components/ui";
import { fmt, range, SystemSummary, useData } from "../data";

type It = { markdown: string; dev: Record<string, SystemSummary> };

const STEPS = [
  { v: "v1", title: "Iteration 0 · first live run (prompts v1)", text: "Baseline: the cartographer wrote the code's behavior into the map as if it were documented, so one planted bug was shielded (“contract laundering”)." },
  { v: "v2", title: "Iteration 1 · prompts v2 (kept)", text: "Contracts must come from written text; the map is a teammate's summary, never evidence. Same rule for every role; nothing about the dev bugs." },
  { v: "single", title: "Baseline v1 → v2 (student decision D-033)", text: "The single agent stopped early and skipped a module, so its prompt now requires covering every module before stopping." },
];

export default function Iterations() {
  const it = useData<It>("iterations");
  if (!it) return <Loading />;
  const d = it.dev;
  const val = (s: string, k: string) => range(d[s], k)?.mean ?? null;
  const pairs = [["multi-v1", "multi-v2"], ["single-v1", "single-v2"]];
  const chart = (a: string, b: string) => ["recall", "precision", "cost_usd"].map((k) => ({
    name: k === "cost_usd" ? "cost ($)" : k, before: val(a, k), after: val(b, k) }));
  return (
    <>
      <PageHead title="Iterations" lede="Tuning used only the 3-bug dev fixture; the official benchmarks stayed sealed until the recorded runs. Each change has a recorded weakness, hypothesis and measured effect." />
      <div className="timeline">
        {STEPS.map((s) => (
          <div key={s.v} className="tl-item decided"><b>{s.title}</b><br /><span className="small">{s.text}</span></div>
        ))}
      </div>
      <div className="grid2">
        {pairs.map(([a, b]) => d[a] && d[b] && (
          <Section key={a} title={`${a} → ${b} on the dev fixture`}
            takeaway={`Recall ${fmt(val(a, "recall"))} → ${fmt(val(b, "recall"))} (n = ${d[a].n} → ${d[b].n} runs).`}>
            <ResponsiveContainer width="100%" height={200}>
              <BarChart data={chart(a, b)} margin={{ top: 10, right: 10, bottom: 0, left: -10 }}>
                {grid}
                <XAxis dataKey="name" tick={axis} />
                <YAxis tick={axis} />
                <Tooltip {...tooltipStyle} formatter={(v: number) => v?.toFixed(2)} />
                <RLegend />
                <Bar dataKey="before" fill="#8b95a5" radius={[6, 6, 0, 0]} isAnimationActive={false} />
                <Bar dataKey="after" fill="#4f7cff" radius={[6, 6, 0, 0]} isAnimationActive={false} />
              </BarChart>
            </ResponsiveContainer>
          </Section>
        ))}
      </div>
      <Section title="The full iteration log" takeaway="specs/ITERATIONS.md, as committed.">
        <More label="Show it"><Md text={it.markdown} /></More>
      </Section>
    </>
  );
}
