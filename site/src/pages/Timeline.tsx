import { useMemo, useState } from "react";
import { Chip, Loading, Md, More, PageHead, Section, Stat, Stats, Toggle } from "../components/ui";
import { Decision, Entry, useData } from "../data";

export default function Timeline() {
  const entries = useData<Entry[]>("timeline");
  const decisions = useData<Decision[]>("decisions");
  const [tab, setTab] = useState<"prompts" | "decisions">("prompts");
  const [onlyDecided, setOnlyDecided] = useState(false);
  const [who, setWho] = useState<"all" | "student" | "claude">("all");
  const [q, setQ] = useState("");
  const shown = useMemo(() => (entries ?? []).filter((e) =>
    (!onlyDecided || e.decisions.trim()) && (!q || `${e.prompt} ${e.did} ${e.response}`.toLowerCase().includes(q.toLowerCase()))),
  [entries, onlyDecided, q]);
  if (!entries || !decisions) return <Loading />;
  const student = decisions.filter((d) => d.student).length;
  return (
    <>
      <PageHead title="Timeline and contributions" lede="Every prompt the student wrote, verbatim, and what Claude did with it. Student decisions are highlighted." />
      <Stats>
        <Stat value={entries.length} label="Prompt exchanges" />
        <Stat value={decisions.length} label="Recorded design decisions" />
        <Stat value={student} label="Decided by the student" color="#f2a93b" sub="including ones Claude proposed" />
        <Stat value={decisions.length - student} label="Decided by Claude" color="#4f7cff" />
      </Stats>
      <Toggle value={tab} onChange={setTab} options={[{ value: "prompts", label: "Prompts" }, { value: "decisions", label: "Decisions" }]} />
      {tab === "prompts" ? (
        <Section title={`${shown.length} exchanges`} takeaway="Orange dots mark exchanges where the student made a decision.">
          <div className="filters">
            <label className="small"><input type="checkbox" checked={onlyDecided} onChange={(e) => setOnlyDecided(e.target.checked)} /> Only student decisions</label>
            <input placeholder="Search prompts…" value={q} onChange={(e) => setQ(e.target.value)} />
          </div>
          <div className="timeline">
            {shown.map((e) => (
              <div key={e.n} className={`tl-item${e.decisions.trim() ? " decided" : ""}`}>
                <b>#{String(e.n).padStart(3, "0")}</b> <span className="small muted">{e.date} · {e.phase}</span>
                <div className="tl-prompt">{e.prompt}</div>
                {e.decisions.trim() && <div className="small"><Chip color="#f2a93b">student decision</Chip><Md text={e.decisions} /></div>}
                <More label="What Claude did"><Md text={e.did} />{e.response && <><b className="small">Response</b><Md text={e.response} /></>}</More>
              </div>
            ))}
          </div>
        </Section>
      ) : (
        <Section title="Decision log" takeaway="specs/DECISIONS.md: who decided, the options, and why.">
          <Toggle value={who} onChange={setWho} options={[{ value: "all", label: "All" }, { value: "student", label: "Student" }, { value: "claude", label: "Claude" }]} />
          {decisions.filter((d) => who === "all" || (who === "student") === d.student).map((d) => (
            <div key={d.id} className="finding">
              <div className="finding-head"><strong>{d.id}</strong>
                <Chip color={d.student ? "#f2a93b" : "#4f7cff"}>{d.who}</Chip><span className="small muted">{d.date}</span></div>
              <Md text={d.decision} />
              <More label="Options and reason"><p className="small"><b>Options:</b> {d.options}</p><Md text={d.reason} /></More>
            </div>
          ))}
        </Section>
      )}
    </>
  );
}
