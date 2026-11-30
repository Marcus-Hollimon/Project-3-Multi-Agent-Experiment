import { useState } from "react";
import { Loading, PageHead, Section, Stat, Stats } from "../components/ui";
import { useData } from "../data";

type V = { ran_at: string; git_commit: string; seconds: number; command: string;
  tests: { file: string; name: string; seconds: number; outcome: string }[] };

const ABOUT: Record<string, string> = {
  test_grade: "The grader on a toy library with known bugs: true and false positives, broken tests, crashes, pre-existing bugs.",
  test_orchestrate: "The pipeline with scripted fake agents: schema repair, skeptic loop, pre-check, budget cap, ablations.",
  test_single: "The single-agent baseline: budget, pre-check, salvage of partial output.",
  test_guard: "The sandbox hook: allowed and denied tool calls, including escape attempts.",
  test_seal: "The commit-reveal seal: tree hashes, tamper detection.",
  test_inject: "The bug injector: mutants are valid and caught by hidden tests.",
  test_schema: "The output-format checker.",
  test_leakcheck: "The workspace leak check.",
};

export default function Validation() {
  const v = useData<V>("validation");
  const [hover, setHover] = useState<string>("");
  if (!v) return <Loading />;
  const files = [...new Set(v.tests.map((t) => t.file))];
  const passed = v.tests.filter((t) => t.outcome === "passed").length;
  return (
    <>
      <PageHead title="Who checks the checker?" lede="The grader, the pipeline, the sandbox and the seal each have their own tests, which use toy code with known answers and no AI. These are the results from when the site data was built." />
      <Stats>
        <Stat value={`${passed}/${v.tests.length}`} label="Self-tests passing" color={passed === v.tests.length ? "#2fb37a" : "#e0525a"} />
        <Stat value={`${v.seconds}s`} label="Run time" />
        <Stat value={v.git_commit.slice(0, 7)} label="At commit" sub={v.ran_at.replace("T", " ")} />
      </Stats>
      {files.map((f) => {
        const ts = v.tests.filter((t) => t.file === f);
        const key = Object.keys(ABOUT).find((k) => f.includes(k));
        return (
          <Section key={f} title={f.split("/").pop()!} takeaway={key ? ABOUT[key] : undefined}>
            <div className="testgrid">
              {ts.map((t) => (
                <span key={t.name} title={`${t.name}: ${t.outcome}`} onMouseEnter={() => setHover(t.name)}
                  style={{ background: t.outcome === "passed" ? "#2fb37a" : t.outcome === "skipped" ? "#8b95a5" : "#e0525a" }} />
              ))}
            </div>
            <p className="small muted">{ts.length} tests{hover && ts.some((t) => t.name === hover) ? ` · ${hover}` : ""}</p>
          </Section>
        );
      })}
      <Section title="Run them yourself" takeaway="All tests run offline, with no API calls and no cost.">
        <div className="cmd">{v.command}</div>
      </Section>
      <Section title="The end-to-end check" takeaway="Before any agent ran, harness/selfcheck_oracle.py fed the library's own hidden tests to the grader as if they were proofs: it must score recall 1.0 and precision 1.0, and the same tests must all be invalid on the original-only control.">
        <p className="small muted">Its output names each bug's location, so it stayed out of git until the reveal (D-025); it is now in <code>runs/_checks/oracle-*</code>.</p>
      </Section>
    </>
  );
}
