import { Bar, BarChart, CartesianGrid, Cell, ErrorBar, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { Range, SystemSummary, SYSTEMS, sysColor } from "../data";

export const axis = { stroke: "var(--muted)", fontSize: 12 };
export const grid = <CartesianGrid stroke="var(--line)" vertical={false} />;
export const tooltipStyle = {
  contentStyle: { background: "var(--card)", border: "1px solid var(--line)", borderRadius: 8, color: "var(--text)" },
  labelStyle: { color: "var(--text)", fontWeight: 600 },
  itemStyle: { color: "var(--text)" },
  cursor: { fill: "var(--line)", opacity: 0.4 },
};

/** One bar per system: the mean over its runs, with a whisker from the lowest to the highest run. */
export function MetricBars({ summary, systems, metric, height = 220, format = (v: number) => v.toFixed(2), domain }: {
  summary: Record<string, SystemSummary>; systems: string[]; metric: string; height?: number;
  format?: (v: number) => string; domain?: [number, number];
}) {
  const data = systems.filter((s) => summary[s] && summary[s][metric]).map((s) => {
    const r = summary[s][metric] as Range;
    return { name: SYSTEMS[s]?.short ?? s, system: s, mean: r!.mean, err: [r!.mean - r!.min, r!.max - r!.mean],
      min: r!.min, max: r!.max, n: summary[s].n };
  });
  return (
    <ResponsiveContainer width="100%" height={height}>
      <BarChart data={data} margin={{ top: 10, right: 10, bottom: 0, left: -10 }}>
        {grid}
        <XAxis dataKey="name" tick={{ ...axis, fontSize: data.length > 3 ? 11 : 12 }} interval={0}
          angle={data.length > 3 ? -30 : 0} textAnchor={data.length > 3 ? "end" : "middle"} height={data.length > 3 ? 56 : 30} />
        <YAxis tick={axis} domain={domain ?? [0, "auto"]} tickFormatter={(v) => format(v)} />
        <Tooltip {...tooltipStyle} formatter={(_v, _n, p) => {
          const d = p.payload as { mean: number; min: number; max: number; n: number };
          return [`${format(d.mean)}  (runs: ${format(d.min)}–${format(d.max)}, n=${d.n})`, "mean"];
        }} />
        <Bar dataKey="mean" radius={[6, 6, 0, 0]} isAnimationActive={false}>
          {data.map((d) => <Cell key={d.system} fill={sysColor(d.system)} />)}
          <ErrorBar dataKey="err" width={6} stroke="var(--text)" strokeWidth={1.5} />
        </Bar>
      </BarChart>
    </ResponsiveContainer>
  );
}

export function Legend({ systems }: { systems: string[] }) {
  return (
    <div className="legend">
      {systems.map((s) => (
        <span key={s}><i style={{ background: sysColor(s) }} />{SYSTEMS[s]?.label ?? s}</span>
      ))}
    </div>
  );
}
