import { MetricBars } from "../components/charts";
import { Chip, Loading, More, PageHead, Section } from "../components/ui";
import { fmt, range, Results, Run, useData } from "../data";
import { tierIds } from "./Home";

function Verdict({ held }: { held: boolean | null }) {
  if (held === null) return <Chip color="#8b95a5">not tested at scale</Chip>;
  return held ? <Chip color="#2fb37a">supported</Chip> : <Chip color="#e0525a">not supported here</Chip>;
}

export default function WhyMulti() {
  const r = useData<Results>("results");
  const runs = useData<Run[]>("runs");
  if (!r || !runs) return <Loading />;
  const { t1, t3 } = tierIds(r);
  const s = r.benchmarks[t1];
  const m = (sys: string, k: string, b = s) => range(b[sys], k)?.mean ?? NaN;
  const singleCompactions = runs.filter((x) => x.official && x.system === "single-v2")
    .reduce((a, x) => a + (x.usage.total?.compactions ?? 0), 0);
  const reasons = [
    {
      title: "1 · Parallel, independent work", concept: "Concurrent / fan-out",
      claim: "Modules, bug classes and candidates can be examined at the same time.",
      held: m("multi-v2", "wall_min") < m("single-v2", "wall_min"),
      result: `Team ${fmt(m("multi-v2", "wall_min"), 1)} min vs single ${fmt(m("single-v2", "wall_min"), 1)} min per run. The single agent was faster: it needed few steps, so there was little to parallelize.`,
      chart: <MetricBars summary={s} systems={["multi-v2", "single-v2"]} metric="wall_min" format={(v) => v.toFixed(1)} height={170} />,
    },
    {
      title: "2 · Context isolation", concept: "Context protection",
      claim: "A prover for one bug should not carry 40 other suspicions; a hunter should not hold the whole library.",
      held: null,
      result: `Only testable on a larger codebase, which we did not run. On humanize (~1.7k lines) the single agent needed ${singleCompactions} context compactions in its official runs, so context was not the bottleneck at this size. Tier 3 recall: team ${fmt(m("multi-v2", "recall", r.benchmarks[t3]))}, single ${fmt(m("single-v2", "recall", r.benchmarks[t3]))}.`,
      chart: <MetricBars summary={r.benchmarks[t3]} systems={["multi-v2", "single-v2"]} metric="recall" domain={[0, 1]} height={170} />,
    },
    {
      title: "3 · Specialization", concept: "Specialized prompts and tools",
      claim: "Four specialist hunters (boundaries, logic, errors, state) should find more than one generalist.",
      held: m("multi-v2", "recall") > m("multi-v2-generalist", "recall"),
      result: `Generalist hunters reached recall ${fmt(m("multi-v2-generalist", "recall"))} vs ${fmt(m("multi-v2", "recall"))} for specialists, at lower cost. The specialists overlapped: four read each part of the library, and two thirds of their candidates were duplicates (see Conclusions).`,
      chart: <MetricBars summary={s} systems={["multi-v2", "multi-v2-generalist"]} metric="recall" domain={[0, 1]} height={170} />,
    },
    {
      title: "4 · Maker-checker", concept: "Maker-checker loop",
      claim: "The agent that suspects a bug should not be the one that decides it is real.",
      held: m("multi-v2", "precision") > m("multi-v2-no-skeptic", "precision"),
      result: `Without the skeptic, precision fell from ${fmt(m("multi-v2", "precision"))} to ${fmt(m("multi-v2-no-skeptic", "precision"))} while recall rose from ${fmt(m("multi-v2", "recall"))} to ${fmt(m("multi-v2-no-skeptic", "recall"))}: a trade-off, not a free gain. The code pre-check (a script) is part of every system, including the single agent.`,
      chart: <MetricBars summary={s} systems={["multi-v2", "multi-v2-no-skeptic"]} metric="precision" domain={[0, 1]} height={170} />,
    },
  ];
  return (
    <>
      <PageHead title="Why multi-agent? We tested each reason"
        lede={<>The design rests on four reasons from the lecture. Each was turned into a measurement before the runs. Here is what held up on tier 1 (20 injected bugs) and, where useful, tier 3.</>} />
      <div className="grid2">
        {reasons.map((x) => (
          <Section key={x.title} title={x.title} takeaway={<><Verdict held={x.held} /> <span className="small">{x.concept}</span></>}>
            <p>{x.claim}</p>
            {x.chart}
            <p className="small">{x.result}</p>
          </Section>
        ))}
      </div>
      <Section title="The cost side" takeaway={`The lecture predicts multi-agent costs 3–10× more. Measured: ${fmt(m("multi-v2", "cost_usd") / m("single-v2", "cost_usd"), 1)}× on tier 1 and ${fmt(m("multi-v2", "cost_usd", r.benchmarks[t3]) / m("single-v2", "cost_usd", r.benchmarks[t3]), 1)}× on tier 3.`}>
        <More>
          <p>The project's success criterion was that the extra tokens buy measurably more proven bugs and fewer false
            alarms, “or we explain honestly why not”. On these benchmarks they did not: the single agent, given the same
            tools, the same docs-first instructions and the same script pre-check, matched the team. The likely reason is
            visible in its tool log: many planted bugs break a documented example, which one agent can check in a few commands.</p>
        </More>
      </Section>
    </>
  );
}
