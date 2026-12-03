import { useState } from "react";
import { CartesianGrid, ResponsiveContainer, Scatter, ScatterChart, Tooltip, XAxis, YAxis, ZAxis } from "recharts";
import { axis, Legend, MetricBars, tooltipStyle } from "../components/charts";
import { Loading, More, PageHead, Section, Toggle } from "../components/ui";
import { benchLabel, fmt, range, Results as R, Run, sysColor, SYSTEM_ORDER, SYSTEMS, useData } from "../data";

export default function Results() {
  const r = useData<R>("results");
  const runs = useData<Run[]>("runs");
  const [bench, setBench] = useState("");
  const [prec, setPrec] = useState<"precision" | "precision_excl_preexisting">("precision");
  if (!r || !runs) return <Loading />;
  const b = bench || r.official.find((x) => x.includes("t1-s20261129"))!;
  const s = r.benchmarks[b];
  const systems = SYSTEM_ORDER.filter((k) => s[k]);
  const proofSystems = systems.filter((k) => k !== "multi-v2-no-prover");
  const pts = runs.filter((x) => x.benchmark === b && x.metrics && x.status === "complete" && x.system !== "multi-v2-no-prover")
    .map((x) => ({ system: x.system, recall: x.metrics!.recall as number, precision: x.metrics![prec] as number,
      cost: x.usage.total.cost_usd, id: x.id }));
  const m = (k: string, key: string) => range(s[k], key)?.mean;
  return (
    <>
      <PageHead title="Results" lede="Every system ran 3 times on each official benchmark. Bars show the mean; whiskers show the lowest and highest run." />
      <Toggle value={b} onChange={setBench} options={[...r.official].reverse().map((x) => ({ value: x, label: benchLabel(x) }))} />
      <Legend systems={systems} />
      <div className="grid2">
        <Section title="Recall: share of planted bugs proven"
          takeaway={`Team ${fmt(m("multi-v2", "recall"))}, single agent ${fmt(m("single-v2", "recall"))}.`}>
          <MetricBars summary={s} systems={proofSystems} metric="recall" domain={[0, 1]} />
        </Section>
        <Section title="Precision: share of proven bugs that are real"
          takeaway={<><Toggle value={prec} onChange={setPrec} options={[{ value: "precision", label: "Official" },
            { value: "precision_excl_preexisting", label: "Excl. possible pre-existing" }]} /></>}>
          <MetricBars summary={s} systems={proofSystems} metric={prec} domain={[0, 1]} />
          <p className="small muted">Official precision counts possible pre-existing bugs (proofs that also crash inside the
            original library, D-030) against the system, as fixed before the runs. The second figure (D-031) leaves them out.</p>
        </Section>
        <Section title="Cost per run (USD)" takeaway={`The team costs ${fmt((m("multi-v2", "cost_usd") ?? 0) / (m("single-v2", "cost_usd") ?? 1), 1)}× the single agent here.`}>
          <MetricBars summary={s} systems={systems} metric="cost_usd" format={(v) => `$${v.toFixed(2)}`} />
        </Section>
        <Section title="Every run: precision vs recall" takeaway="Each dot is one run. Top right is best.">
          <ResponsiveContainer width="100%" height={240}>
            <ScatterChart margin={{ top: 10, right: 10, bottom: 10, left: -10 }}>
              <CartesianGrid stroke="var(--line)" />
              <XAxis type="number" dataKey="recall" name="recall" domain={[0, 1]} tick={axis} label={{ value: "recall", position: "insideBottom", offset: -4, fill: "var(--muted)", fontSize: 12 }} />
              <YAxis type="number" dataKey="precision" name="precision" domain={[0, 1]} tick={axis} />
              <ZAxis range={[70, 70]} />
              <Tooltip {...tooltipStyle} formatter={(v: number) => v.toFixed(2)} />
              {proofSystems.map((k) => (
                <Scatter key={k} name={SYSTEMS[k]?.short ?? k} data={pts.filter((p) => p.system === k)} fill={sysColor(k)} isAnimationActive={false} />
              ))}
            </ScatterChart>
          </ResponsiveContainer>
        </Section>
      </div>
      <Section title="All metrics" takeaway="The same table the repo's harness/compare.py prints.">
        <More label="Show the raw table">
          <div className="table-wrap">
            <table className="table">
              <thead><tr><th>Metric</th>{systems.map((k) => <th key={k}>{SYSTEMS[k]?.short ?? k} (n={s[k].n})</th>)}</tr></thead>
              <tbody>
                {r.metrics.map((mt) => (
                  <tr key={mt.key}><td>{mt.label}</td>
                    {systems.map((k) => {
                      const v = range(s[k], mt.key);
                      return <td key={k}>{v ? `${fmt(v.mean)}${v.min !== v.max ? ` (${fmt(v.min)}–${fmt(v.max)})` : ""}` : "—"}</td>;
                    })}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <p className="small muted">Runs: {systems.map((k) => (s[k].runs as string[]).join(", ")).join(" · ")}</p>
        </More>
      </Section>
    </>
  );
}
