import { Bar, BarChart, Cell, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { axis, grid, tooltipStyle } from "../components/charts";
import { Chip, Loading, More, PageHead, Section, Stat, Stats } from "../components/ui";
import { fmt, range, Results, sysColor, SYSTEMS, usd, useData } from "../data";
import { tierIds } from "./Home";

type OverlapMean = { hunters: number; candidates: number; triaged: number; duplicate_share: number; bugs_located: number;
  hunters_per_located_bug: number; bugs_named_by_one_hunter: number };
type OverlapRun = { run: string; generalist_in_team: boolean; duplicate_share: number; hunters_per_located_bug: number;
  specialists_only?: { duplicate_share: number; hunters_per_located_bug: number } };
type OverlapSys = { mean: OverlapMean; runs: OverlapRun[]; runs_with_generalist?: number;
  specialists_only_mean?: { duplicate_share: number; hunters_per_located_bug: number; bugs_located: number } };
type Overlap = { rule: string; benchmarks: Record<string, Record<string, OverlapSys>> };
type Alarm = { run: string; id: string; function: string; trigger_input: string; contract_citation: string;
  result_on_original: string; proof: string };
type Review = { reviewer: string; decision: "real_upstream_bug" | "false_alarm" | null; decided: string | null;
  claude_recommendation: string; claude_reasons: string[]; alarms: Alarm[] };
type Bench = { control?: { benchmark_id: string; review: Review | null } };

// The student's own words, verbatim from PROMPT_LOG entry 032.
const STUDENT_LESSON = "It seems this is a good lesson that multi agent stuff is mostly unjustified, and the work has to genuinely 100% parallel, like each agent splitting off to do reasearch and do entirely different searches. If many are looking at the same thing in this case, it didn't do much better than just 1.";

function Mark({ v }: { v: "yes" | "no" | "open" | "review" }) {
  return v === "yes" ? <Chip color="#2fb37a">met</Chip> : v === "no" ? <Chip color="#e0525a">not met</Chip>
    : v === "review" ? <Chip color="#f2a93b">awaiting review</Chip> : <Chip color="#8b95a5">not measured</Chip>;
}

export default function Conclusions() {
  const r = useData<Results>("results");
  const o = useData<Overlap>("overlap");
  const b = useData<Bench>("benchmark");
  const meta = useData<{ repo: string }>("meta");
  if (!r || !o || !b) return <Loading />;
  const ctl = b.control, rev = ctl?.review ?? null;
  const cs = ctl ? r.benchmarks[ctl.benchmark_id]?.["multi-v2"] : undefined;
  const alarms = cs ? (range(cs, "control_alarms")?.values ?? []) : [];
  const claimsCtl = cs ? (range(cs, "claims")?.values ?? []) : [];
  const ctlVerdict: "yes" | "no" | "open" | "review" = !alarms.length ? "open"
    : alarms.every((a) => a <= 1) || rev?.decision === "real_upstream_bug" ? "yes"
    : rev?.decision === "false_alarm" ? "no" : "review";
  const { t1, t3, t1b } = tierIds(r);
  const s = r.benchmarks[t1];
  const m = (sys: string, k: string, b = s) => range(b[sys], k)?.mean ?? NaN;
  const ov = o.benchmarks[t1];
  const spec = ov["multi-v2"].mean, gen = ov["multi-v2-generalist"].mean;
  const spOnly = ov["multi-v2"].specialists_only_mean;
  const cleanRun = ov["multi-v2"].runs.find((x) => !x.generalist_in_team);
  const spAll = [...ov["multi-v2"].runs, ...(t1b ? o.benchmarks[t1b]?.["multi-v2"]?.runs ?? [] : [])]
    .map((x) => x.specialists_only ?? x).map((x) => x.duplicate_share);
  const pair = [{ name: "Specialists (team)", system: "multi-v2", ...spec }, { name: "Generalists", system: "multi-v2-generalist", ...gen }];
  const criteria: { c: string; target: string; got: string; v: "yes" | "no" | "open" | "review" }[] = [
    { c: "Precision", target: "≥ 0.9", v: m("multi-v2", "precision") >= 0.9 ? "yes" : "no",
      got: `Team ${fmt(m("multi-v2", "precision"))}, single ${fmt(m("single-v2", "precision"))}` },
    { c: "Recall on injected bugs", target: "≥ 0.6", v: m("multi-v2", "recall") >= 0.6 ? "yes" : "no",
      got: `Team ${fmt(m("multi-v2", "recall"))} (runs ${fmt(range(s["multi-v2"], "recall")!.min)}–${fmt(range(s["multi-v2"], "recall")!.max)}); single ${fmt(m("single-v2", "recall"))}; generalist ${fmt(m("multi-v2-generalist", "recall"))}` },
    { c: "Clean controls", target: "≤ 1 false alarm per clean run", v: ctlVerdict,
      got: alarms.length
        ? `${alarms.length} team runs on the unmodified library: ${alarms.join(", ")} proven alarms. ${alarms.some((a) => a > 1)
          ? `The alarms are one crash on huge integers that the docstrings say is handled; ${rev?.decision ? `the student's review: ${rev.decision.replace(/_/g, " ")}` : "they await the student's review (real upstream bug or false alarm)"}.` : ""}`
        : "Not run." },
    { c: "Beats the single agent", target: "more proven bugs at a comparable budget, or explain why not", v: "no",
      got: `Tie on recall at ${fmt(m("multi-v2", "cost_usd") / m("single-v2", "cost_usd"), 1)}× the cost. Explained below.` },
    { c: "Reproducible", target: "every number from committed data and scripts", v: "yes",
      got: "The seal verifies from a fresh clone; grading and every chart are scripts, with no AI." },
  ];
  return (
    <>
      <PageHead title="Conclusions"
        lede="What the experiment showed, measured against the success criteria we set before the runs, and what we take from it." />

      <Section title="Did we meet our own success criteria?"
        takeaway={(() => {
          const n = (v: string) => criteria.filter((x) => x.v === v).length;
          const parts = [`${n("yes")} of ${criteria.length} met`, `${n("no")} not met`];
          if (n("review")) parts.push(`${n("review")} awaiting the student's review`);
          if (n("open")) parts.push(`${n("open")} not measured`);
          return `${parts.join(", ")}. The proof requirement worked; the team did not earn its cost.`;
        })()}>
        <div className="table-wrap">
          <table className="table">
            <thead><tr><th>Criterion</th><th>Target</th><th>Measured (tier 1 unless noted, mean of 3 runs)</th><th></th></tr></thead>
            <tbody>{criteria.map((x) => <tr key={x.c}><td><b>{x.c}</b></td><td>{x.target}</td><td>{x.got}</td><td><Mark v={x.v} /></td></tr>)}</tbody>
          </table>
        </div>
      </Section>

      {ctl && alarms.length > 0 && (
        <Section title="Clean controls: the team on the unmodified library"
          takeaway={<>Three team runs on humanize 4.17.0 with no bugs planted. The hunters still raised{" "}
            {claimsCtl.join(", ")} suspicions per run, and an ordinary AI reviewer would have reported all of them. The prover and
            the script stopped all but {alarms.reduce((a, x) => a + x, 0)}, which were proven in a single run.</>}>
          <Stats>
            {alarms.map((a, i) => <Stat key={i} value={a} label={`Run ${i + 1}: proven alarms`} sub={`${claimsCtl[i]} suspicions raised`}
              color={a ? "#f2a93b" : "#2fb37a"} />)}
          </Stats>
          {rev && rev.alarms.length > 0 && (
            <>
              <h3>The {rev.alarms.length} alarms, for review</h3>
              <p className="small">Each test crashes with <code>OverflowError</code> on the original library. The spec has a person,
                not a script or an AI, decide whether a control alarm is a false alarm or a real bug already in the library.{" "}
                <b>Decision: {rev.decision ? rev.decision.replace(/_/g, " ") : `pending (${rev.reviewer})`}.</b></p>
              <div className="table-wrap">
                <table className="table">
                  <thead><tr><th>Function</th><th>Input</th><th>What the docs promise</th><th>Proof</th></tr></thead>
                  <tbody>{rev.alarms.map((a) => (
                    <tr key={a.id}><td><code>{a.function}</code></td><td><code>{a.trigger_input}</code></td>
                      <td className="small">{a.contract_citation}</td>
                      <td>{meta ? <a href={`${meta.repo}/blob/main/${a.proof}`}>{a.id}</a> : a.id}</td></tr>
                  ))}</tbody>
                </table>
              </div>
              <More label={`Claude's recommendation: ${rev.claude_recommendation.replace(/_/g, " ")}`}>
                <ul className="small">{rev.claude_reasons.map((x) => <li key={x}>{x}</li>)}</ul>
              </More>
            </>
          )}
        </Section>
      )}

      <Section title="Why the team didn't beat one agent: its hunters looked at the same code"
        takeaway={<>Four specialist hunters (plus a generalist in most runs, D-041) read each part of the library. {Math.round(spec.duplicate_share * 100)}% of their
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
        {spOnly && (
          <p>
            <b>Was it the stray generalist?</b> No. Most team runs also had one generalist hunter per shard (D-041), so we
            measured the specialists alone (D-043). Hunters work in parallel and never see each other's output, so leaving
            the generalist's candidates out shows what the four specialists produced by themselves.
            {cleanRun && <> The one tier-1 run without a generalist had {Math.round(cleanRun.duplicate_share * 100)}% duplicates
              and {fmt(cleanRun.hunters_per_located_bug, 1)} hunters per located bug.</>} Across all six team runs on both
            20-bug sets, the specialists alone made {Math.round(Math.min(...spAll) * 100)}–{Math.round(Math.max(...spAll) * 100)}%
            duplicates (tier 1 mean {Math.round(spOnly.duplicate_share * 100)}%, {fmt(spOnly.hunters_per_located_bug, 1)} hunters per
            bug), against {Math.round(gen.duplicate_share * 100)}% for two generalists. The generalist added a few points; the
            overlap comes from the specialists.
          </p>
        )}
        <More label="How this is measured">
          <p className="small"><code>harness/overlap.py</code> reads every hunter's raw candidates in the official runs and scores
            them against the revealed answer key with the grader's own rule ({o.rule}). No AI is involved. Duplicates are
            the candidates the triager merged into another hunter's. {SYSTEMS["multi-v2"].label}: {fmt(spec.hunters, 1)} hunters
            reported anything per run; generalists: {fmt(gen.hunters, 0)}.</p>
        </More>
      </Section>

      {t1b && r.benchmarks[t1b]?.["multi-v3"] && o.benchmarks[t1b]?.["multi-v3"] && (() => {
        const s2 = r.benchmarks[t1b], o2 = o.benchmarks[t1b];
        const v2 = o2["multi-v2"].mean, v3 = o2["multi-v3"].mean;
        const row = (sys: string) => ({ rec: m(sys, "recall", s2), prec: m(sys, "precision", s2), cost: m(sys, "cost_usd", s2) });
        const a = row("multi-v2"), b3 = row("multi-v3"), sg = row("single-v2");
        return (
          <Section title="Iteration 2: fix the weaknesses, test on bugs nobody had seen"
            takeaway={<>v3 kept the v2 prompts but used one generalist hunter per shard and a second prover for every candidate left unproven.
              On a freshly sealed set of 20 bugs it matched v2 (recall {fmt(b3.rec)} vs {fmt(a.rec)}) at {Math.round((1 - b3.cost / a.cost) * 100)}% lower
              cost, so by the rule fixed in advance it was <b>reverted</b> (no recall gain). The single agent reached {fmt(sg.rec)} for {usd(sg.cost)}.</>}>
            <Stats>
              <Stat value={`${Math.round(v2.duplicate_share * 100)}% → ${Math.round(v3.duplicate_share * 100)}%`} label="Duplicate candidates, v2 → v3"
                sub={`both located ${fmt(v2.bugs_located, 0)} of 20 bugs`} color={sysColor("multi-v3")} />
              <Stat value={`${usd(a.cost)} → ${usd(b3.cost)}`} label="Cost per run, v2 → v3" color={sysColor("multi-v3")} />
              <Stat value={`${fmt(a.rec)} / ${fmt(b3.rec)} / ${fmt(sg.rec)}`} label="Recall: v2 / v3 / single agent" sub="3 runs each; differences within the spread" />
            </Stats>
            <p>The overlap finding replicated on fresh bugs. But the second prover was triggered only twice in three runs and proved
              neither: on this benchmark the first prover already proved nearly everything that survived triage. We had taken the
              bottleneck from one benchmark; the new one lost its bugs earlier, in finding and triage.</p>
            <More label="How this was kept honest">
              <p className="small">The change, the prediction and the keep/revert rule were committed before any run, and the new
                benchmark (seed = build date, same generator) was sealed in <code>benchmark/SEAL.txt</code> before any agent saw it.
                Details: <code>specs/ITERATIONS.md</code>, iteration 2; decision D-040. While analysing it we found that most v2 runs had
                4 specialists + 1 generalist per shard instead of 4 (a default-list bug, D-041); every run records its real list.</p>
            </More>
          </Section>
        );
      })()}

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
            <li>Clean controls were run for the team only, not the single agent.</li>
            <li>No-prover claims are scored by location, which is generous to that ablation.</li>
            <li>Tuning stopped after one iteration: the dev fixture reached recall 1.0 and could not show further gains.</li>
          </ul>
        </Section>
        <Section title="What we would do next">
          <ol className="small">
            <li>Run the single agent on the clean control too, and report the huge-integer crash upstream if the review confirms it.</li>
            <li>Test context isolation for real: two libraries (~5k lines), team vs single.</li>
            <li>Spend the extra agents where the bottleneck is: several provers per located-but-unproven bug, not more hunters.</li>
          </ol>
        </Section>
      </div>
      <p className="small muted">Written up in full in <code>specs/SUMMATIVE.md</code>.</p>
    </>
  );
}
