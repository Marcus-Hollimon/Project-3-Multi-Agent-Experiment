import { Bar, BarChart, Cell, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { axis, grid, tooltipStyle } from "../components/charts";
import { Chip, Loading, More, PageHead, Section, Stat, Stats } from "../components/ui";
import { fmt, range, Results, sysColor, SYSTEMS, useData } from "../data";
import { tierIds } from "./Home";

type OverlapMean = { hunters: number; candidates: number; triaged: number; duplicate_share: number; bugs_located: number;
  hunters_per_located_bug: number; bugs_named_by_one_hunter: number };
type Overlap = { rule: string; benchmarks: Record<string, Record<string, { mean: OverlapMean }>> };

// The student's own words, verbatim from PROMPT_LOG entry 032.
const STUDENT_LESSON = "It seems this is a good lesson that multi agent stuff is mostly unjustified, and the work has to genuinely 100% parallel, like each agent splitting off to do reasearch and do entirely different searches. If many are looking at the same thing in this case, it didn't do much better than just 1.";

function Mark({ v }: { v: "yes" | "no" | "open" }) {
  return v === "yes" ? <Chip color="#2fb37a">met</Chip> : v === "no" ? <Chip color="#e0525a">not met</Chip> : <Chip color="#8b95a5">not measured</Chip>;
}

export default function Conclusions() {
  const r = useData<Results>("results");
  const o = useData<Overlap>("overlap");
  if (!r || !o) return <Loading />;
  const { t1, t3 } = tierIds(r);
  const s = r.benchmarks[t1];
  const m = (sys: string, k: string, b = s) => range(b[sys], k)?.mean ?? NaN;
  const ov = o.benchmarks[t1];
  const spec = ov["multi-v2"].mean, gen = ov["multi-v2-generalist"].mean;
  const pair = [{ name: "Specialists (team)", system: "multi-v2", ...spec }, { name: "Generalists", system: "multi-v2-generalist", ...gen }];
  const criteria: { c: string; target: string; got: string; v: "yes" | "no" | "open" }[] = [
    { c: "Precision", target: "≥ 0.9", v: m("multi-v2", "precision") >= 0.9 ? "yes" : "no",
      got: `Team ${fmt(m("multi-v2", "precision"))}, single ${fmt(m("single-v2", "precision"))}` },
    { c: "Recall on injected bugs", target: "≥ 0.6", v: m("multi-v2", "recall") >= 0.6 ? "yes" : "no",
      got: `Team ${fmt(m("multi-v2", "recall"))} (runs ${fmt(range(s["multi-v2"], "recall")!.min)}–${fmt(range(s["multi-v2"], "recall")!.max)}); single ${fmt(m("single-v2", "recall"))}; generalist ${fmt(m("multi-v2-generalist", "recall"))}` },
    { c: "Clean controls", target: "≤ 1 false alarm per clean run", v: "open",
      got: "No run on the unmodified library was made. On tier 1 none of the team's proofs failed on the original library, so none would have been an alarm on clean code." },
    { c: "Beats the single agent", target: "more proven bugs at a comparable budget, or explain why not", v: "no",
      got: `Tie on recall at ${fmt(m("multi-v2", "cost_usd") / m("single-v2", "cost_usd"), 1)}× the cost. Explained below.` },
    { c: "Reproducible", target: "every number from committed data and scripts", v: "yes",
      got: "The seal verifies from a fresh clone; grading and every chart are scripts, with no AI." },
  ];
  return (
    <>
      <PageHead title="Conclusions"
        lede="What the experiment showed, measured against the success criteria we set before the runs, and what we take from it." />

      <Section title="Did we meet our own success criteria?" takeaway="Two of five met, two not met, one not measured. The proof requirement worked; the team did not earn its cost.">
        <div className="table-wrap">
          <table className="table">
            <thead><tr><th>Criterion</th><th>Target</th><th>Measured (tier 1, mean of 3 runs)</th><th></th></tr></thead>
            <tbody>{criteria.map((x) => <tr key={x.c}><td><b>{x.c}</b></td><td>{x.target}</td><td>{x.got}</td><td><Mark v={x.v} /></td></tr>)}</tbody>
          </table>
        </div>
      </Section>

      <Section title="Why the team didn't beat one agent: its hunters looked at the same code"
        takeaway={<>Four specialist hunters read each part of the library. {Math.round(spec.duplicate_share * 100)}% of their
          candidates repeated another hunter's, and each bug they located was named by {fmt(spec.hunters_per_located_bug, 1)} hunters.
          Two generalists, each on its own half, located about as many bugs ({fmt(gen.bugs_located, 1)} vs {fmt(spec.bugs_located, 1)} of 20) with
          almost no overlap.</>}>
        <Stats>
          <Stat value={`${fmt(spec.candidates, 0)} → ${fmt(spec.triaged, 0)}`} label="Specialists: raw candidates → after merging duplicates" color={sysColor("multi-v2")} />
          <Stat value={`${fmt(gen.candidates, 0)} → ${fmt(gen.triaged, 0)}`} label="Generalists: raw candidates → after merging" color={sysColor("multi-v2-generalist")} />
          <Stat value={`${fmt(m("multi-v2", "location_recall"))} vs ${fmt(m("multi-v2", "recall"))}`} label="Team: bugs located vs bugs proven"
            sub="the loss is in proving, not finding" />
        </Stats>
        <div className="grid2">
          {([["duplicate_share", "Share of candidates that were duplicates", (v: number) => `${Math.round(v * 100)}%`, [0, 1]],
             ["hunters_per_located_bug", "Hunters naming each located bug", (v: number) => v.toFixed(1), [0, 4]]] as const).map(([k, t, f, d]) => (
            <div key={k}>
              <h3>{t}</h3>
              <ResponsiveContainer width="100%" height={190}>
                <BarChart data={pair} margin={{ top: 10, right: 10, bottom: 0, left: -10 }}>
                  {grid}
                  <XAxis dataKey="name" tick={axis} interval={0} />
                  <YAxis tick={axis} domain={d as [number, number]} tickFormatter={(v) => f(v)} />
                  <Tooltip {...tooltipStyle} formatter={(v) => [f(v as number), "mean of 3 runs"]} />
                  <Bar dataKey={k} radius={[6, 6, 0, 0]} isAnimationActive={false}>
                    {pair.map((p) => <Cell key={p.system} fill={sysColor(p.system)} />)}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>
          ))}
        </div>
        <More label="How this is measured">
          <p className="small"><code>harness/overlap.py</code> reads every hunter's raw candidates in the official runs and scores
            them against the revealed answer key with the grader's own rule ({o.rule}). No AI is involved. Duplicates are
            the candidates the triager merged into another hunter's. {SYSTEMS["multi-v2"].label}: {fmt(spec.hunters, 1)} hunters
            reported anything per run; generalists: {fmt(gen.hunters, 0)}.</p>
        </More>
      </Section>

      <Section title="The lesson" takeaway={<><Chip color="#f2a93b">student conclusion</Chip> In the student's words, after seeing the results:</>}>
        <blockquote className="quote">{STUDENT_LESSON}</blockquote>
        <p className="small muted">Verbatim from <a href="#/timeline">PROMPT_LOG entry 032</a>. The overlap numbers above support it directly.</p>
        <h3>What we add</h3>
        <ul>
          <li><b>Split the work, not the viewpoint.</b> Agents earn their cost when each gets a different piece: a different
            shard, source or search. Several agents reading the same code with different instructions mostly repeat each other.</li>
          <li><b>The bottleneck decides.</b> Here finding was easy and proving was hard. More finders added cost, not bugs.</li>
          <li><b>Measure against one strong agent first.</b> With the same tools and the same script check, one agent was hard
            to beat. The lecture's 3–10× cost warning held: {fmt(m("multi-v2", "cost_usd") / m("single-v2", "cost_usd"), 1)}× on tier 1,{" "}
            {fmt(m("multi-v2", "cost_usd", r.benchmarks[t3]) / m("single-v2", "cost_usd", r.benchmarks[t3]), 1)}× on tier 3.</li>
          <li><b>What the result does not cover.</b> We could not test context isolation: humanize (~1.7k lines) fits in one
            agent's context. A codebase too large for one context, or a task needing many independent searches, is where
            splitting is said to be necessary, and this experiment says nothing against that.</li>
        </ul>
      </Section>

      <div className="grid2">
        <Section title="Limitations">
          <ul className="small">
            <li>3 runs per system; the team's tier-1 recall spread was 0.40–0.70, so smaller differences are not claimed.</li>
            <li>One library, one model (Sonnet 5.5, medium effort).</li>
            <li>No clean-control runs.</li>
            <li>No-prover claims are scored by location, which is generous to that ablation.</li>
            <li>Tuning stopped after one iteration: the dev fixture reached recall 1.0 and could not show further gains.</li>
          </ul>
        </Section>
        <Section title="What we would do next">
          <ol className="small">
            <li>Run clean controls (the unmodified library, ×3) to close the open criterion.</li>
            <li>Test context isolation for real: two libraries (~5k lines), team vs single.</li>
            <li>Spend the extra agents where the bottleneck is: several provers per located-but-unproven bug, not more hunters.</li>
          </ol>
        </Section>
      </div>
      <p className="small muted">Written up in full in <code>specs/SUMMATIVE.md</code>.</p>
    </>
  );
}
