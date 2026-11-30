import { useState } from "react";
import { Bar, BarChart, Legend as RLegend, Line, LineChart, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { axis, grid, tooltipStyle } from "../components/charts";
import { Loading, More, PageHead, Section, Stat, Stats, Toggle } from "../components/ui";
import { benchLabel, ROLES, Run, STAGE_ROLE, SYSTEM_ORDER, SYSTEMS, useData, usd } from "../data";

const STAGES = ["map", "hunt", "triage", "prove", "check", "single"];

type Dev = { source: string; models: string[]; calls: number;
  total: { input_tokens: number; output_tokens: number; cache_read_input_tokens: number; cache_creation_input_tokens: number };
  compactions: { ts: string; pre_tokens: number | null; trigger: string }[];
  prompts: { ts: string; entry: number | null; calls: number; output_tokens: number }[];
  series: { ts: string; context: number; output: number }[] };
const M = (v: number) => (v >= 1e6 ? `${(v / 1e6).toFixed(1)}M` : v >= 1e3 ? `${Math.round(v / 1e3)}k` : String(v));

/** The Claude Code conversation that built the project (spec 04): context size per call, with the manual compactions. */
function DevTokens({ d }: { d: Dev }) {
  const series = d.series.map((x, i) => ({ i: i + 1, ...x }));
  const marks = d.compactions.map((c) => series.find((x) => x.ts >= c.ts)?.i).filter((x): x is number => !!x);
  const prompts = d.prompts.map((p) => ({ name: p.entry ? `#${p.entry}` : "·", ...p }));
  return (
    <Section title="Development: the Claude Code session that built this"
      takeaway={`${d.calls} model calls produced ${M(d.total.output_tokens)} output tokens and re-read ${M(d.total.cache_read_input_tokens)} tokens of cached context. The context grew until the student compacted it, ${d.compactions.length} times.`}>
      <Stats>
        <Stat value={M(d.total.output_tokens)} label="Output tokens (development)" />
        <Stat value={M(d.total.cache_read_input_tokens)} label="Cached context re-read" sub="each call re-reads the conversation so far" />
        <Stat value={d.compactions.length} label="Manual compactions" sub="dashed lines below" />
      </Stats>
      <h3>Context size per call</h3>
      <ResponsiveContainer width="100%" height={220}>
        <LineChart data={series} margin={{ top: 10, right: 10, bottom: 0, left: 0 }}>
          {grid}
          <XAxis dataKey="i" tick={axis} label={{ value: "model call", position: "insideBottomRight", offset: -2, fill: "var(--muted)", fontSize: 11 }} />
          <YAxis tick={axis} tickFormatter={M} />
          <Tooltip {...tooltipStyle} labelFormatter={(i) => `call ${i} · ${series[(i as number) - 1]?.ts.replace("T", " ").slice(0, 16)} UTC`}
            formatter={(v) => [M(v as number), "context tokens"]} />
          {marks.map((x) => <ReferenceLine key={x} x={x} stroke="#e0525a" strokeDasharray="4 3" />)}
          <Line dataKey="context" stroke="#4f7cff" dot={false} strokeWidth={1.5} isAnimationActive={false} />
        </LineChart>
      </ResponsiveContainer>
      <h3>Output tokens per student prompt</h3>
      <ResponsiveContainer width="100%" height={200}>
        <BarChart data={prompts} margin={{ top: 10, right: 10, bottom: 0, left: 0 }}>
          {grid}
          <XAxis dataKey="name" tick={{ ...axis, fontSize: 10 }} interval="preserveStartEnd" />
          <YAxis tick={axis} tickFormatter={M} />
          <Tooltip {...tooltipStyle} formatter={(v, _n, p) => [`${M(v as number)} (${(p.payload as { calls: number }).calls} calls)`, "output tokens"]}
            labelFormatter={(l) => (l === "·" ? "prompt not logged as its own entry" : `PROMPT_LOG entry ${String(l).slice(1)}`)} />
          <Bar dataKey="output_tokens" fill="#22a699" radius={[4, 4, 0, 0]} isAnimationActive={false} />
        </BarChart>
      </ResponsiveContainer>
      <p className="small muted">From <code>results/dev_tokens.json</code>, written by <code>harness/dev_tokens.py</code> from the local
        transcript ({d.source}; models: {d.models.join(", ")}). Only numbers are exported, no transcript text. Bars are labelled with
        the matching prompt-log entry on the <a href="#/timeline">Timeline</a>.</p>
    </Section>
  );
}

export default function Tokens() {
  const runs = useData<Run[]>("runs");
  const dev = useData<Dev>("dev_tokens");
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
      </Section>
      {dev && <DevTokens d={dev} />}
    </>
  );
}
