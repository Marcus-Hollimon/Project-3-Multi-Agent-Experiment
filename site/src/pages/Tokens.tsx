import { useState } from "react";
import { Bar, BarChart, Legend as RLegend, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { axis, grid, tooltipStyle } from "../components/charts";
import { Loading, More, PageHead, Section, Stat, Stats, Toggle } from "../components/ui";
import { benchLabel, ROLES, Run, STAGE_ROLE, SYSTEM_ORDER, SYSTEMS, useData, usd } from "../data";

const STAGES = ["map", "hunt", "triage", "prove", "check", "single"];

export default function Tokens() {
  const runs = useData<Run[]>("runs");
  const [bench, setBench] = useState("");
  const [measure, setMeasure] = useState<"cost_usd" | "output_tokens">("cost_usd");
  if (!runs) return <Loading />;
  const official = [...new Set(runs.filter((r) => r.official).map((r) => r.benchmark))].sort().reverse();
  const b = bench || official.find((x) => x.includes("t1")) || official[0];
  const rs = runs.filter((r) => r.benchmark === b && r.status === "complete");
  const systems = SYSTEM_ORDER.filter((s) => rs.some((r) => r.system === s));
  const data = systems.map((s) => {
    const mine = rs.filter((r) => r.system === s);
    const row: Record<string, number | string> = { name: SYSTEMS[s]?.short ?? s };
    for (const st of STAGES) {
      const vals = mine.map((r) => (r.usage.by_stage?.[st]?.[measure] as number) ?? 0);
      const v = vals.reduce((a, x) => a + x, 0) / mine.length;
      if (v) row[st] = +v.toFixed(measure === "cost_usd" ? 3 : 0);
    }
    return row;
  });
  const all = runs.filter((r) => r.usage.total);
  const total = all.reduce((a, r) => a + (r.usage.total.cost_usd ?? 0), 0);
  const tokens = all.reduce((a, r) => a + r.usage.total.input_tokens + r.usage.total.output_tokens
    + r.usage.total.cache_read_input_tokens + r.usage.total.cache_creation_input_tokens, 0);
  return (
    <>
      <PageHead title="Tokens and cost" lede="Every agent call records its tokens and cost (usage.json in each run). Here is where they went." />
      <Stats>
        <Stat value={usd(total)} label="All agent runs, total cost" sub={`${all.length} runs, dev and official`} />
        <Stat value={`${(tokens / 1e6).toFixed(1)}M`} label="Tokens processed" sub="mostly cached context re-reads" />
        <Stat value={all.reduce((a, r) => a + (r.usage.total.agents ?? 0), 0)} label="Agent calls" />
      </Stats>
      <Toggle value={b} onChange={setBench} options={official.map((x) => ({ value: x, label: benchLabel(x) }))} />
      <Section title="Mean per run, by pipeline stage"
        takeaway="Proving and checking dominate the team's cost; the single agent is one call.">
        <Toggle value={measure} onChange={setMeasure} options={[{ value: "cost_usd", label: "Cost (USD)" }, { value: "output_tokens", label: "Output tokens" }]} />
        <ResponsiveContainer width="100%" height={280}>
          <BarChart data={data} margin={{ top: 10, right: 10, bottom: 0, left: 0 }}>
            {grid}
            <XAxis dataKey="name" tick={axis} interval={0} />
            <YAxis tick={axis} />
            <Tooltip {...tooltipStyle} />
            <RLegend />
            {STAGES.map((st) => (
              <Bar key={st} dataKey={st} stackId="a" name={ROLES[STAGE_ROLE[st]].label} fill={ROLES[STAGE_ROLE[st]].color} isAnimationActive={false} />
            ))}
          </BarChart>
        </ResponsiveContainer>
      </Section>
      <Section title="Every run">
        <More label="Show the table">
          <div className="table-wrap">
            <table className="table">
              <thead><tr><th>Run</th><th>Agents</th><th>Output tokens</th><th>Cache reads</th><th>Cost</th></tr></thead>
              <tbody>
                {[...all].reverse().map((r) => (
                  <tr key={r.id}><td><a href={r.url}>{r.id}</a></td><td>{r.usage.total.agents}</td>
                    <td>{r.usage.total.output_tokens.toLocaleString()}</td><td>{r.usage.total.cache_read_input_tokens.toLocaleString()}</td>
                    <td>{usd(r.usage.total.cost_usd)}</td></tr>
                ))}
              </tbody>
            </table>
          </div>
        </More>
        <p className="small muted">Development tokens (this conversation with Claude Code, which built the project) are not metered per prompt, so they are not shown; the prompt log is on the Timeline page.</p>
      </Section>
    </>
  );
}
