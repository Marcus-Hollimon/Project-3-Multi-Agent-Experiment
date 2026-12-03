import { Legend, MetricBars } from "../components/charts";
import { Loading, More, PageHead, Section, Stat, Stats } from "../components/ui";
import { benchLabel, fmt, range, Results, sysColor, useData, usd } from "../data";

export const MAIN = ["multi-v2", "single-v2"];

export function tierIds(r: Results) {
  return { t1: r.official.find((b) => b.includes("t1-s20261129"))!, t3: r.official.find((b) => b.includes("hist"))!,
           t1b: r.official.find((b) => b.includes("t1-s20261202")) };   // t1b: iteration 2's fresh benchmark (D-040)
}

export default function Home() {
  const r = useData<Results>("results");
  const meta = useData<{ repo: string }>("meta");
  if (!r) return <Loading />;
  const { t1, t3 } = tierIds(r);
  const s1 = r.benchmarks[t1];
  const team = s1["multi-v2"], single = s1["single-v2"];
  const recallT = range(team, "recall")!, recallS = range(single, "recall")!;
  const costT = range(team, "cost_usd")!, costS = range(single, "cost_usd")!;
  const fpT = range(team, "false_positive")!;
  const ratio = costT.mean / costS.mean;
  return (
    <>
      <PageHead title="A bug hunter that has to prove every bug"
        lede={<>A team of AI agents searches a real Python library for planted bugs. A bug only counts if it comes
          with a test that <b>fails on the buggy code and passes on the original</b>, and a script, not an AI,
          checks that.</>} />

      <Section title="Headline result (tier 1, 20 injected bugs)"
        takeaway={<>The proof requirement works: the team reported {fmt(fpT.mean)} false positives on average. But a
          single agent with the same tools and the same proof check found as many bugs for about {fmt(ratio, 0)}× less money.</>}>
        <Stats>
          <Stat value={fmt(recallT.mean)} label="Team recall (share of planted bugs proven)" color={sysColor("multi-v2")}
            sub={`3 runs: ${fmt(recallT.min)}–${fmt(recallT.max)}`} />
          <Stat value={fmt(recallS.mean)} label="Single-agent recall" color={sysColor("single-v2")}
            sub={`3 runs: ${fmt(recallS.min)}–${fmt(recallS.max)}`} />
          <Stat value={fmt(range(team, "precision")!.mean)} label="Team precision (proven bugs that are real)" color={sysColor("multi-v2")} />
          <Stat value={`${usd(costT.mean)} vs ${usd(costS.mean)}`} label="Cost per run: team vs single" />
        </Stats>
      </Section>

      <div className="grid2">
        <Section title="Bugs found" takeaway="Mean over 3 runs; whiskers show the lowest and highest run.">
          <MetricBars summary={s1} systems={MAIN} metric="recall" domain={[0, 1]} />
        </Section>
        <Section title="Cost per run (USD)" takeaway="Same model and effort for both; only the architecture differs.">
          <MetricBars summary={s1} systems={MAIN} metric="cost_usd" format={(v) => `$${v.toFixed(2)}`} />
        </Section>
      </div>
      <Legend systems={MAIN} />

      <Section title={`And on harder, real bugs (${benchLabel(t3)})`}
        takeaway={<>On 8 bugs taken from humanize's own history, both mostly fail: team recall{" "}
          {fmt(range(r.benchmarks[t3]["multi-v2"], "recall")!.mean)}, single agent{" "}
          {fmt(range(r.benchmarks[t3]["single-v2"], "recall")!.mean)}.</>}>
        <MetricBars summary={r.benchmarks[t3]} systems={MAIN} metric="recall" domain={[0, 1]} height={180} />
        <p className="small muted">Details on the <a href="#/results">Results</a> page.</p>
      </Section>

      <Section title="What we learned" takeaway={<>Extra agents only pay off when each one does genuinely different work. Our
          specialist hunters mostly read the same code and repeated each other; two generalists on separate halves did as well.</>}>
        <p className="small" style={{ margin: 0 }}>Success criteria, the overlap measurement and the lessons are on the{" "}
          <a href="#/conclusions">Conclusions</a> page.</p>
      </Section>

      <Section title="Check it yourself" takeaway="Three commands re-grade a run from the committed data, with no AI involved.">
        <div className="cmd">git clone {meta?.repo ?? "<repo>"}{"\n"}cd Project-3-Multi-Agent-Experiment</div>
        <div className="cmd">python benchmark/seal.py --verify        # the answer key matches the seal committed before the runs</div>
        <div className="cmd">python harness/grade.py --run-dir runs/&lt;run_id&gt;   # re-runs every proof on buggy, original and single-bug code</div>
        <More>
          <p>The grader writes <code>grade.json</code> next to the run and refuses to overwrite an existing one, so grade
            into a copy of the run folder. The answer key is sealed (hashed) in <code>benchmark/SEAL.txt</code>, committed
            before the first agent run; see the <a href="#/benchmark">Benchmark</a> page for the commit times.</p>
        </More>
      </Section>
    </>
  );
}
