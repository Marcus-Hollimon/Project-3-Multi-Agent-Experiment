import { useState } from "react";
import { Bar, BarChart, Legend as RLegend, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { axis, grid, tooltipStyle } from "../components/charts";
import { Loading, More, PageHead, Section, Stat, Stats, Toggle } from "../components/ui";
import { benchLabel, fmt, range, Results, SYSTEMS, useData } from "../data";

const SHOWN = ["multi-v2-no-prover", "multi-v2", "single-v2"];

export default function Problem() {
  const r = useData<Results>("results");
  const [bench, setBench] = useState("");
  if (!r) return <Loading />;
  const b = bench || r.official.find((x) => x.includes("t1"))!;
  const s = r.benchmarks[b];
  const np = s["multi-v2-no-prover"];
  const m = (k: string, key: string) => range(s[k], key)?.mean ?? 0;
  const bars = SHOWN.filter((k) => s[k]).map((k) => {
    const isNp = k === "multi-v2-no-prover";
    const total = isNp ? m(k, "claims") : m(k, "proven");
    const bad = isNp ? m(k, "false_alarms") : m(k, "false_positive") + m(k, "invalid_proof");
    return { name: SYSTEMS[k].short, ok: +(total - bad).toFixed(2), bad: +bad.toFixed(2) };
  });
  const npFalse = range(np, "false_alarms");
  return (
    <>
      <PageHead title="The problem: AI bug reports are opinions"
        lede="An ordinary AI reviewer says “this looks like a bug”. A developer has no cheap way to check, so many reports get ignored, real ones included. Our rule: no proof, no bug." />
      <Toggle value={b} onChange={setBench}
        options={r.official.slice().reverse().map((x) => ({ value: x, label: benchLabel(x) }))} />

      {np ? (
        <Section title="The ordinary AI reviewer (our no-prover ablation)"
          takeaway={npFalse && npFalse.mean === 0
            ? "On this benchmark every claim it made named a function that really had a planted bug, so the false-alarm problem did not show up here. We report that as measured."
            : `On average ${fmt(npFalse?.mean, 1)} of its ${fmt(range(np, "claims")?.mean, 1)} claims per run named a function with no planted bug.`}>
          <Stats>
            <Stat value={fmt(range(np, "claims")?.mean, 1)} label="Claims per run" color={SYSTEMS["multi-v2-no-prover"].color} />
            <Stat value={fmt(npFalse?.mean, 1)} label="Claims not at a planted bug" color={SYSTEMS["multi-v2-no-prover"].color} />
            <Stat value={fmt(range(np, "location_recall")?.mean)} label="Share of planted bugs it pointed at" sub="by location, no proof" />
            <Stat value="0" label="Claims a script could re-check" sub="a claim has no test to run" />
          </Stats>
          <More label="How claims are scored (D-034)">
            <p>A claim is a <b>hit</b> if it names the file and function of a planted bug. The rule is generous: the right
              function is enough, even with the wrong reason, so the false-alarm count is a lower bound. A claim about a real
              bug that was already in humanize also counts as a false alarm, because no script can confirm it.</p>
          </More>
        </Section>
      ) : (
        <Section title="The ordinary AI reviewer" takeaway="The no-prover ablation was run on tier 1 only; switch the tab to see it." >{null}</Section>
      )}

      <Section title="What gets reported: unverified claims vs script-checked proofs"
        takeaway="With the proof rule every reported bug comes with a test anyone can re-run. Red is what failed: claims not at a planted bug, or proofs the grader rejected.">
        <ResponsiveContainer width="100%" height={240}>
          <BarChart data={bars} margin={{ top: 10, right: 10, bottom: 0, left: -10 }}>
            {grid}
            <XAxis dataKey="name" tick={axis} />
            <YAxis tick={axis} />
            <Tooltip {...tooltipStyle} />
            <RLegend />
            <Bar dataKey="ok" name="At a planted bug / valid proof" stackId="a" fill="#2fb37a" isAnimationActive={false} />
            <Bar dataKey="bad" name="False alarm / rejected by grader" stackId="a" fill="#e0525a" radius={[6, 6, 0, 0]} isAnimationActive={false} />
          </BarChart>
        </ResponsiveContainer>
        <p className="small muted">Means per run. “No prover” counts claims, checked by location only; the others count proofs, checked by running them.</p>
      </Section>
    </>
  );
}
