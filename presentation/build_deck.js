// Builds presentation/Proof-Backed-Bug-Hunt.pptx. Every number below is copied from committed results:
// specs/RESULTS.md, specs/ITERATIONS.md, specs/SUMMATIVE.md, results/*.json (see the notes on each slide).
// Run:  cd presentation; npm install; node build_deck.js [path/to/apply_theme.js]
const pptxgen = require("pptxgenjs");

const OUT = "Proof-Backed-Bug-Hunt.pptx";
const SITE = "marcus-hollimon.github.io/Project-3-Multi-Agent-Experiment";

const THEME = {
  name: "Proof-Backed Bug Hunt",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1B2433", lt1: "FFFFFF", dk2: "22344F", lt2: "F4F1EA",
    accent1: "D99A1E", // amber: the bug
    accent2: "2E8B5E", // green: PASS
    accent3: "C0443A", // red: FAIL
    accent4: "3F6FA3", // blue
    accent5: "8A93A3", // grey
    accent6: "6A4C93", // violet
    hlink: "3F6FA3", folHlink: "6A4C93",
  },
};
const HEX = THEME.colors;

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625 in
pres.author = "Marcus Hollimon";
pres.title = "Proof-Backed Bug Hunt";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;
const S = pres.ShapeType;

// ---------- layouts ----------
pres.defineSlideMaster({
  title: "DARK",
  background: { color: C.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.5, w: 6.0, h: 0.8,
      fontSize: 34, bold: true, color: C.background1, align: "left", valign: "top", margin: 0 }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: C.background2 },
  margin: [0.5, 0.5, 0.5, 0.5],
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.52, w: 9.0, h: 0.62,
      fontSize: 24, bold: true, color: C.text2, align: "left", valign: "top", margin: 0 }, text: "" } },
    { line: { x: 0.5, y: 5.2, w: 9.0, h: 0, line: { color: C.accent5, width: 0.5 } } },
    { text: { text: "Proof-Backed Bug Hunt  ·  " + SITE,
      options: { x: 0.5, y: 5.25, w: 7.5, h: 0.25, fontSize: 8, color: C.accent5, margin: 0 } } },
  ],
  slideNumber: { x: 9.0, y: 5.25, w: 0.5, h: 0.25, fontSize: 8, color: C.accent5, align: "right" },
});

// ---------- helpers ----------
let warnings = [];
let slideNo = 0;
function plain(t) { return Array.isArray(t) ? t.map((r) => (typeof r === "string" ? r : r.text) + (r.options && r.options.breakLine ? "\n" : "")).join("") : t; }
// Rough fit check: Calibri averages ~0.5 em per character.
function checkFit(text, o) {
  const fs = o.fontSize || 12, m = o.margin === 0 ? 0 : 0.1;
  const cpl = Math.max(1, Math.floor((o.w - 2 * m) / (fs * 0.0072)));
  const lines = plain(text).split("\n").reduce((n, p) => n + Math.max(1, Math.ceil(p.length / cpl)), 0);
  const need = lines * fs * 1.22 / 72 + 2 * m + (o.paraSpaceAfter ? (lines - 1) * o.paraSpaceAfter / 72 : 0);
  if (need > o.h + 0.02) warnings.push(`slide ${slideNo}: "${plain(text).slice(0, 40)}" needs ${need.toFixed(2)}in, box ${o.h}in`);
}
let objN = 0;
function T(slide, text, o) {
  if (o.w && o.h && !o.noCheck) checkFit(text, o);
  delete o.noCheck;
  slide.addText(text, { isTextBox: true, objectName: `t${slideNo}-${++objN}`, ...o });
}
function newSlide(master, section, title) {
  slideNo++;
  const s = pres.addSlide({ masterName: master, sectionTitle: section });
  if (title) s.addText(title, { placeholder: "title" });
  return s;
}
const PHASE = {
  "SUMMARY": C.text2, "DESIGN": C.accent4, "IMPLEMENT": C.accent6, "TEST & EVALUATE": C.accent1,
  "REFINE": C.accent2, "ITERATE": C.accent2, "SUMMATIVE EVALUATION": C.accent3, "LOOKING BACK": C.accent5,
};
function chip(slide, label, x, y, fill, color, right) {
  const w = label.length * 0.082 + 0.36;
  if (right) x = x - w;
  slide.addText(label, { isTextBox: true, objectName: `chip${slideNo}-${++objN}`, x, y, w, h: 0.26,
    shape: S.roundRect, rectRadius: 0.13, fill: { color: fill }, color: color || C.background1,
    fontSize: 9, bold: true, charSpacing: 1, align: "center", valign: "middle", margin: 0 });
  return w;
}
function phase(slide, label) { chip(slide, label, 0.5, 0.18, PHASE[label]); }
function card(slide, x, y, w, h, opts = {}) {
  slide.addShape(S.roundRect, { objectName: `card${slideNo}-${++objN}`, x, y, w, h, rectRadius: 0.08,
    fill: { color: opts.fill || C.background1 }, line: { color: opts.line || C.accent5, width: opts.lineW || 0.5 } });
}
function bullets(items, o = {}) {
  return items.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < items.length - 1, ...o } }));
}
function arrow(slide, x1, y1, x2, y2, color) {
  slide.addShape(S.line, { x: x1, y: y1, w: x2 - x1, h: y2 - y1,
    line: { color: color || C.accent5, width: 1.25, endArrowType: "triangle" } });
}
function chartBase(extra) {
  return {
    catAxisLabelColor: HEX.dk1, valAxisLabelColor: HEX.accent5, catAxisLabelFontFace: "+mn-lt",
    valAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", titleFontFace: "+mn-lt",
    catAxisLabelFontSize: 10, valAxisLabelFontSize: 9, dataLabelFontSize: 10, titleFontSize: 11,
    titleColor: HEX.dk2, showTitle: true, showValue: true, dataLabelColor: HEX.dk1,
    valGridLine: { color: "DDD8CC", size: 0.5 }, catGridLine: { style: "none" },
    showLegend: false, catAxisLineShow: false, valAxisLineShow: false, ...extra,
  };
}

// ---------- 1. Title ----------
pres.addSection({ title: "Opening" });
{
  const s = newSlide("DARK", "Opening");
  chip(s, "PROJECT 3 · OPTION 2 · MULTI-AGENT PIPELINE", 0.6, 1.0, C.accent1, C.text1);
  s.addText("Proof-Backed Bug Hunt", { placeholder: "title" });
  T(s, "A bug only counts if a test proves it. Does a team of AI agents find more proven bugs than one agent?",
    { x: 0.6, y: 2.45, w: 5.4, h: 0.9, fontSize: 16, color: C.background2, margin: 0 });
  T(s, "Marcus Hollimon  ·  December 2026", { x: 0.6, y: 3.85, w: 5.4, h: 0.3, fontSize: 12, color: C.accent5, margin: 0 });
  T(s, SITE, { x: 0.6, y: 4.15, w: 5.4, h: 0.3, fontSize: 11, color: C.accent1, margin: 0 });
  // a test result card: the motif of the whole project
  card(s, 6.55, 1.25, 2.95, 3.1, { fill: C.text1, line: C.text1 });
  T(s, "test_proof.py", { x: 6.75, y: 1.4, w: 2.6, h: 0.3, fontFace: "Courier New", fontSize: 11, color: C.background2, margin: 0 });
  T(s, "on the buggy code", { x: 6.75, y: 1.95, w: 1.6, h: 0.3, fontSize: 11, color: C.accent5, margin: 0 });
  chip(s, "FAIL", 8.55, 1.97, C.accent3);
  T(s, "on the original", { x: 6.75, y: 2.45, w: 1.6, h: 0.3, fontSize: 11, color: C.accent5, margin: 0 });
  chip(s, "PASS", 8.55, 2.47, C.accent2);
  s.addShape(S.line, { x: 6.75, y: 3.0, w: 2.55, h: 0, line: { color: C.accent5, width: 0.5 } });
  T(s, "Checked by a script, not an AI  →  credited as a proven bug",
    { x: 6.75, y: 3.15, w: 2.6, h: 0.9, fontSize: 12, bold: true, color: C.accent1, margin: 0 });
  s.addNotes("Project 3, option 2: a multi-agent pipeline. Our system hunts bugs in a real Python library, humanize 4.17.0, but it is not allowed to claim a bug, only to prove one. A proof is a test that fails on the buggy code and passes on the original; a script checks both. The question: does a team of agents find more proven bugs than one agent with the same tools?");
}

// ---------- 2. Answer up front ----------
{
  const s = newSlide("CONTENT", "Opening", "The answer up front: proofs worked, the team didn't win");
  phase(s, "SUMMARY");
  const stats = [
    ["0", "false positives from the team on 20 planted bugs", "tier 1, 3 runs; precision 0.98", C.accent2],
    [[{ text: "0.58" }, { text: " vs 0.60", options: { fontSize: 20 } }], "recall: team of agents vs one agent", "a tie within the team's own spread (0.40–0.70)", C.accent4],
    ["8.7×", "the team's cost for that tie", "$2.02 vs $0.23 per run", C.accent3],
  ];
  stats.forEach(([big, label, sub, col], i) => {
    const x = 0.5 + i * 3.07;
    card(s, x, 1.45, 2.86, 2.3);
    T(s, big, { x: x + 0.2, y: 1.6, w: 2.46, h: 0.85, fontSize: 36, bold: true, color: col, fontFace: "Cambria", margin: 0, noCheck: true });
    T(s, label, { x: x + 0.2, y: 2.5, w: 2.46, h: 0.6, fontSize: 13, bold: true, color: C.text1, margin: 0 });
    T(s, sub, { x: x + 0.2, y: 3.15, w: 2.46, h: 0.5, fontSize: 11, color: C.accent5, margin: 0 });
  });
  T(s, [
    { text: "Requiring proof did its job. Adding agents did not: ", options: { bold: true } },
    { text: "the specialist hunters mostly read the same code and found the same bugs. 3 of 5 pre-set success criteria met; we explain the 2 that weren't." },
  ], { x: 0.5, y: 4.0, w: 9.0, h: 0.8, fontSize: 14, color: C.text1, margin: 0 });
  s.addNotes("The short version before the details. The proof requirement worked: across three runs on twenty planted bugs, the team reported zero false positives. But one agent with the same tools found as many bugs, 0.60 against 0.58, for about one eighth of the cost. The rest of the talk follows the assignment's steps: design, implement, test and evaluate, refine, iterate, and the summative evaluation.");
}

// ---------- 3. DESIGN: problem ----------
pres.addSection({ title: "Design" });
{
  const s = newSlide("CONTENT", "Design", "The problem: an AI's \"this is a bug\" is only an opinion");
  phase(s, "DESIGN");
  T(s, bullets([
    "AI code reviewers flag many things that aren't bugs. Developers learn to ignore them, and real bugs get ignored too.",
    "The issue is trust: a skeptical developer has no cheap way to check a claim.",
    "Our rule: the system may not claim a bug, only prove one, with an executable test.",
    "In the experiment we know the original code, so a script can check every proof. No AI judges the results.",
  ]), { x: 0.5, y: 1.4, w: 4.6, h: 3.5, fontSize: 13, color: C.text1, paraSpaceAfter: 8, valign: "top" });
  // proof diagram
  card(s, 5.45, 1.45, 4.05, 3.35);
  T(s, "What counts as a proven bug", { x: 5.65, y: 1.55, w: 3.7, h: 0.35, fontSize: 13, bold: true, color: C.text2, margin: 0 });
  const rows = [["Agent's test on the buggy code", "FAIL", C.accent3], ["Same test on the original", "PASS", C.accent2], ["Test on a copy with only that one bug", "FAIL", C.accent3]];
  rows.forEach(([t, r, col], i) => {
    const y = 2.05 + i * 0.6;
    T(s, t, { x: 5.65, y, w: 2.75, h: 0.45, fontSize: 12, color: C.text1, margin: 0, valign: "middle" });
    chip(s, r, 8.55, y + 0.1, col);
  });
  T(s, "All three, checked by grade.py  →  TRUE POSITIVE, matched to the bug it proves",
    { x: 5.65, y: 3.95, w: 3.7, h: 0.7, fontSize: 12, bold: true, color: C.accent2, margin: 0 });
  s.addNotes("Design, part one: the problem. AI reviewers cry wolf, so people stop listening. A claim is an opinion; a failing test is evidence. In a real project you only have the first check, the test fails on the current code. In our experiment we also have the original code, so the grader script also checks that the test passes there, and runs it on a copy with only one planted bug to attribute it. That removes AI judgment from grading entirely.");
}

// ---------- 4. DESIGN: why multi-agent ----------
{
  const s = newSlide("CONTENT", "Design", "Why multi-agent? Four reasons, each turned into a test");
  phase(s, "DESIGN");
  const hdr = (t) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 } } });
  const rows = [
    [hdr("Reason"), hdr("Lecture pattern"), hdr("How we tested it")],
    ["Parallel work: each module, bug class and suspect can be handled separately", "Concurrent fan-out", "Wall-clock time and recall vs one agent"],
    ["Context isolation: a prover should not hold 40 other suspicions", "Context protection", "Recall as the codebase grows"],
    ["Specialization: finding bugs and writing strict tests need different prompts", "Specialized prompts and tools", "4 specialist hunters vs 1 generalist per shard"],
    ["Maker-checker: the agent that suspects a bug should not decide it is real", "Maker-checker loop", "With vs without the Skeptic and the Prover"],
  ];
  s.addTable(rows, { x: 0.5, y: 1.4, w: 9.0, colW: [4.1, 2.0, 2.9], fontSize: 12, color: C.text1,
    fill: { color: C.background1 }, border: { type: "solid", pt: 0.5, color: "CFC8B8" }, margin: 0.08, valign: "middle" });
  T(s, [
    { text: "The cost we expected: ", options: { bold: true } },
    { text: "the lecture warns multi-agent uses 3–10× the tokens. Our claim was only that the extra tokens buy more proven bugs and fewer false alarms. If not, that is a result to report." },
  ], { x: 0.5, y: 4.3, w: 9.0, h: 0.7, fontSize: 12, color: C.text1, margin: 0 });
  s.addNotes("Design, part two: why multi-agent rather than one agent. The lecture lists the reasons to split work: parallelism, context isolation, specialization, and maker-checker. We wrote each one down as a hypothesis with a test, before building anything, and a single-agent baseline to beat. The lecture also warns of 3 to 10 times the tokens, so the bar was: the extra cost must buy measurably more proven bugs.");
}

// ---------- 5. IMPLEMENT: pipeline ----------
pres.addSection({ title: "Implement" });
{
  const s = newSlide("CONTENT", "Implement", "The agents and their roles");
  phase(s, "IMPLEMENT");
  T(s, "Orchestrator: plain Python, no LLM. Starts each agent, enforces budgets, logs every token, writes the run folder.",
    { x: 0.5, y: 1.3, w: 9.0, h: 0.4, fontSize: 11, italic: true, color: C.text2, margin: 0, align: "center",
      shape: S.roundRect, rectRadius: 0.06, fill: { color: C.background1 }, line: { color: C.accent5, width: 0.5 } });
  const boxes = [
    ["Cartographer", "×1", "Maps modules, functions and what the docs promise"],
    ["Hunters", "×8–10, parallel", "One per bug class × code shard; list suspects"],
    ["Triager", "×1", "Merges duplicates, ranks, caps the list"],
    ["Provers", "parallel", "Write a pytest test that fails on the current code"],
    ["Skeptic", "maker-checker", "Is the expected behavior really documented? Up to 2 rounds back"],
    ["Reporter", "×1", "Proven / unproven / rejected"],
  ];
  const bw = 1.34, gap = 0.192;
  boxes.forEach(([name, n, role], i) => {
    const x = 0.5 + i * (bw + gap);
    const col = i === 4 ? C.accent3 : i === 3 ? C.accent2 : C.text2;
    T(s, [{ text: name, options: { bold: true, fontSize: 12, breakLine: true } }, { text: n, options: { fontSize: 9 } }],
      { x, y: 1.95, w: bw, h: 0.7, shape: S.roundRect, rectRadius: 0.08, fill: { color: col }, color: C.background1,
        align: "center", valign: "middle", margin: 0.04, noCheck: true });
    T(s, role, { x, y: 2.75, w: bw, h: 0.85, fontSize: 9.5, color: C.text1, align: "center", margin: 0.02, valign: "top" });
    if (i < boxes.length - 1) arrow(s, x + bw + 0.02, 2.3, x + bw + gap - 0.02, 2.3);
  });
  // maker-checker loop arrow back from skeptic to provers
  T(s, "↺ rejections go back", { x: 0.5 + 3 * (bw + gap) + 0.6, y: 1.72, w: 1.6, h: 0.22, fontSize: 8.5, color: C.accent3, margin: 0, align: "center", noCheck: true });
  s.addShape(S.line, { x: 0.5, y: 3.75, w: 9.0, h: 0, line: { color: C.accent3, width: 1, dashType: "dash" } });
  T(s, "agents stop here; nothing below is visible to them", { x: 3.2, y: 3.62, w: 3.6, h: 0.25, fontSize: 9, color: C.accent3, align: "center", margin: 0,
    fill: { color: C.background2 }, noCheck: true });
  T(s, [{ text: "Grader (script): ", options: { bold: true } }, { text: "runs every proof on the buggy, original and single-bug code; scores it against the sealed answer key." }],
    { x: 0.5, y: 4.0, w: 9.0, h: 0.45, fontSize: 12, color: C.text1, margin: 0, align: "center" });
  T(s, "Patterns from the lecture: orchestrator-worker · sequential stages with gates · concurrent fan-out · maker-checker loop",
    { x: 0.5, y: 4.6, w: 9.0, h: 0.35, fontSize: 10.5, color: C.accent5, margin: 0, align: "center" });
  s.addNotes("Implement: the pipeline. A Python orchestrator, not an LLM, runs six kinds of agent. The Cartographer maps the library and what its docs promise. Hunters, one per bug class times code shard, list suspects in parallel. The Triager merges and ranks them. Provers write a failing test for each. The Skeptic checks the expected behavior really is documented and can send a proof back twice. The Reporter writes the result. Below the dashed line is the grader, which the agents never see.");
}

// ---------- 6. IMPLEMENT: how we specified agents ----------
{
  const s = newSlide("CONTENT", "Implement", "How we specified the agents: specs first, then code");
  phase(s, "IMPLEMENT");
  const items = [
    ["Specs before code", "6 spec files (problem, agents, benchmark, grading, experiment, site) reviewed by the student first. If code and spec disagree, the spec wins or is changed on record."],
    ["JSON contracts", "Every agent returns JSON checked against a schema in agents/schemas/. Free-text output counts as a failure."],
    ["Versioned prompts", "Each role's prompt is a file (agents/hunter.v2.md). Every run records which version it used."],
    ["Decision log", "39 decisions, each with who made it (student or Claude), the options and the reason."],
    ["Sandbox and guard", "Each agent works in a copy outside the repo. A hook blocks network, installs and outside paths, and logs every tool call."],
    ["Tested harness", "92 self-tests. The grader was checked on a toy library with known answers before any agent ran."],
  ];
  items.forEach(([h, b], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.5 + col * 3.07, y = 1.4 + row * 1.85;
    card(s, x, y, 2.86, 1.7);
    T(s, h, { x: x + 0.15, y: y + 0.12, w: 2.56, h: 0.32, fontSize: 13, bold: true, color: C.accent6, margin: 0 });
    T(s, b, { x: x + 0.15, y: y + 0.48, w: 2.56, h: 1.15, fontSize: 10.5, color: C.text1, margin: 0, valign: "top" });
  });
  s.addNotes("How we specified the agents. We wrote the specs first and the student reviewed them. Each agent has a versioned prompt file and a JSON schema for its output, so a run is reproducible and checkable. Every design decision is logged with who made it. Agents run in a sandbox copy, can't reach the network or the answer key, and every tool call is logged. The harness itself has 92 tests.");
}

// ---------- 7. Benchmark and fairness ----------
{
  const s = newSlide("CONTENT", "Implement", "A fair test: sealed planted bugs and a strong baseline");
  phase(s, "IMPLEMENT");
  const tiers = [
    ["Dev fixture", "3 bugs", "Used only for tuning prompts", C.accent5],
    ["Tier 1", "20 bugs", "Injected by script, seed fixed by a date rule", C.accent4],
    ["Tier 3", "8 bugs", "Real bugs from humanize's own history", C.accent1],
    ["Clean control", "0 bugs", "The unmodified library: any \"proof\" is an alarm", C.accent2],
  ];
  tiers.forEach(([n, b, d, col], i) => {
    const x = 0.5 + i * 2.3;
    card(s, x, 1.4, 2.12, 1.85, { line: col, lineW: 1.5 });
    T(s, n, { x: x + 0.15, y: 1.5, w: 1.82, h: 0.3, fontSize: 12, bold: true, color: col, margin: 0 });
    T(s, b, { x: x + 0.15, y: 1.82, w: 1.82, h: 0.55, fontSize: 26, bold: true, fontFace: "Cambria", color: C.text1, margin: 0, noCheck: true });
    T(s, d, { x: x + 0.15, y: 2.45, w: 1.82, h: 0.7, fontSize: 10.5, color: C.text1, margin: 0, valign: "top" });
  });
  T(s, bullets([
    "Sealed before the first official run: the answer key was hashed and the hash committed (9a6aa8a). Revealed afterwards; the seal verifies from a fresh clone.",
    "Single-agent baseline: same model (Sonnet 5.5), tools, sandbox and code pre-check, and a budget equal to the team's average cost.",
    "3 runs per system on every benchmark: 39 recorded runs, $49.43 of agent calls in total.",
  ]), { x: 0.5, y: 3.45, w: 9.0, h: 1.6, fontSize: 12, color: C.text1, paraSpaceAfter: 6, valign: "top" });
  s.addNotes("To make the comparison fair: tuning happened only on a separate 3-bug dev fixture. The official tier 1 has 20 planted bugs generated by a script, and the answer key was sealed with a hash committed before any official run. Tier 3 uses real historical bugs, and the clean control has none. The single-agent baseline got the same model, tools and budget. Three runs per system, thirty runs in total, about 38 dollars.");
}

// ---------- 8. TEST & EVALUATE: first run ----------
pres.addSection({ title: "Test, refine, iterate" });
{
  const s = newSlide("CONTENT", "Test, refine, iterate", "First run (v1): it worked, and showed three weaknesses");
  phase(s, "TEST & EVALUATE");
  const funnel = [["17", "suspects from the hunters", 4.1], ["6", "after triage", 3.1], ["3", "proven", 2.1]];
  funnel.forEach(([n, l, w], i) => {
    const y = 1.45 + i * 0.72;
    T(s, [{ text: n, options: { fontSize: 20, bold: true } }, { text: "   " + l, options: { fontSize: 11 } }],
      { x: 0.5, y, w, h: 0.58, shape: S.roundRect, rectRadius: 0.06, fill: { color: i === 2 ? C.accent2 : C.text2 },
        color: C.background1, align: "left", margin: [0, 0, 0, 10], valign: "middle", noCheck: true });
  });
  T(s, "Dev fixture: recall 0.67 (2 of 3), precision 0.67, $1.60, 23 agent calls, 4.4 min",
    { x: 0.5, y: 3.7, w: 4.0, h: 0.6, fontSize: 11, color: C.accent5, margin: 0 });
  const weak = [
    ["Contract laundering", "The Cartographer wrote the code's own behavior into the \"documented\" contract, so the Prover gave up on a real bug."],
    ["Guard false alarms", "9 of 11 blocked tool calls were harmless (\"...\" in JSON matched the \"..\" path rule)."],
    ["Real bugs looked like bad proofs", "A test that crashes on the original too was labelled \"broken test\", though it was a bug already in humanize."],
  ];
  weak.forEach(([h, b], i) => {
    const y = 1.4 + i * 1.22;
    card(s, 5.0, y, 4.5, 1.08);
    chip(s, String(i + 1), 5.12, y + 0.12, C.accent1, C.text1);
    T(s, h, { x: 5.7, y: y + 0.1, w: 3.7, h: 0.3, fontSize: 12, bold: true, color: C.text1, margin: 0 });
    T(s, b, { x: 5.7, y: y + 0.42, w: 3.7, h: 0.6, fontSize: 10, color: C.text1, margin: 0, valign: "top" });
  });
  s.addNotes("Test and evaluate. The first full run on the dev fixture worked end to end: 17 suspects, 6 after triage, 3 proven. Recall and precision were both two thirds. Reading the run folder showed three weaknesses. The biggest: the Cartographer described what the code does and labelled it as the documentation, so a real bug looked intended. Second, the safety guard blocked harmless commands. Third, a test that also failed on the original was a real pre-existing bug, not a broken test.");
}

// ---------- 9. REFINE ----------
{
  const s = newSlide("CONTENT", "Test, refine, iterate", "Refine (v1 → v2): contracts must quote the docs");
  phase(s, "REFINE");
  T(s, [{ text: "Changed behavior (prompts only)", options: { bold: true, color: C.accent2 } }],
    { x: 0.5, y: 1.35, w: 4.6, h: 0.3, fontSize: 12, margin: 0 });
  T(s, bullets([
    "Cartographer: every contract line must trace to written text; thresholds seen only in code are banned; say \"docs silent\" when they are.",
    "All later agents: the map is a teammate's summary that may be wrong. Quote the docs, not the map.",
    "Prover and Skeptic: an expectation the docs clearly imply is allowed if the test explains why.",
    "Code fixes: guard rules match \"..\" only as a path part (D-029); proofs that fail on the original are labelled \"possible pre-existing\" (D-030).",
  ]), { x: 0.5, y: 1.7, w: 4.6, h: 3.3, fontSize: 11, color: C.text1, paraSpaceAfter: 6, valign: "top" });
  s.addChart(pres.ChartType.bar, [{ name: "Recall", labels: ["v1 (1 run)", "v2 (mean of 3)"], values: [0.667, 1.0] }],
    chartBase({ x: 5.4, y: 1.35, w: 4.1, h: 2.6, barDir: "col", chartColors: [HEX.accent2], title: "Recall on the dev fixture",
      valAxisMaxVal: 1.2, valAxisMinVal: 0, valAxisHidden: true, valGridLine: { style: "none" }, dataLabelFormatCode: "0.00", barGapWidthPct: 80, dataLabelPosition: "outEnd" }));
  T(s, "The missed bug was found and proven in 3 of 3 v2 runs. Cost per run $1.60 → $1.48. Precision 0.67 → 0.69: one run proved 5 real crashes already in humanize. Verdict: v2 kept.",
    { x: 5.4, y: 4.0, w: 4.1, h: 1.0, fontSize: 10.5, color: C.text1, margin: 0 });
  s.addNotes("Refine. We changed the agents' specified behavior, only their prompts: contracts must quote the docs, the map is treated as possibly wrong, and provers may use what the docs clearly imply. We also fixed the guard and added a label for pre-existing bugs, both in code. Result over three runs: recall rose from two thirds to one, the missed bug was proven every time, and cost went down slightly. We kept v2.");
}

// ---------- 10. ITERATE ----------
{
  const s = newSlide("CONTENT", "Test, refine, iterate", "Iterate: two cycles, each judged by a rule set in advance");
  phase(s, "ITERATE");
  const cols = [
    ["Iteration 1 · v1 → v2", "KEPT", C.accent2, [
      "Weakness: contracts copied from the code (first dev run).",
      "Change: prompts (contracts must quote the docs).",
      "Result: dev recall 0.67 → 1.0 in 3 of 3 runs.",
      "Then the 3-bug dev set was saturated, and tuning on the sealed benchmark was not allowed."]],
    ["Iteration 2 · v2 → v3", "REVERTED", C.accent3, [
      "Weaknesses: hunters overlapped (67% duplicates); bugs were located but not proven (tier 1).",
      "Change: orchestration. 1 generalist hunter per shard, and a second prover for every unproven suspect.",
      "Tested on a newly sealed set of 20 bugs nobody had seen.",
      "Rule: keep only if recall rises. It didn't (0.72 vs 0.73), though cost fell 35%."]],
  ];
  cols.forEach(([h, v, col, items], i) => {
    const x = 0.5 + i * 4.6;
    card(s, x, 1.4, 4.4, 3.55);
    T(s, h, { x: x + 0.2, y: 1.52, w: 2.8, h: 0.32, fontSize: 13, bold: true, color: C.text2, margin: 0 });
    chip(s, v, x + 4.25, 1.55, col, C.background1, true);
    T(s, bullets(items), { x: x + 0.2, y: 2.0, w: 4.05, h: 2.9, fontSize: 11, color: C.text1, paraSpaceAfter: 6, valign: "top" });
  });
  s.addNotes("Iterate. We did two refinement cycles, and each was judged by a rule we wrote down before running it. Iteration 1 fixed the prompts and was kept. After the official results showed hunters overlapping and bugs that were located but not proven, iteration 2 changed the orchestration: one generalist hunter per shard, and a second prover for anything left unproven. We tested it on a fresh, sealed set of bugs. It matched v2 at a third less cost but did not find more bugs, so by our own rule it was reverted.");
}

// ---------- 11. Results tier 1 ----------
pres.addSection({ title: "Results" });
{
  const s = newSlide("CONTENT", "Results", "Tier 1: one agent tied the team at a ninth of the cost");
  phase(s, "TEST & EVALUATE");
  const labels = ["Single agent", "No Skeptic", "Generalists", "Team (specialists)"];
  s.addChart(pres.ChartType.bar, [{ name: "Recall", labels, values: [0.6, 0.667, 0.7, 0.583] }],
    chartBase({ x: 0.4, y: 1.3, w: 4.6, h: 2.9, barDir: "bar", chartColors: [HEX.accent4], title: "Recall (proven bugs of 20), mean of 3 runs",
      valAxisMaxVal: 1, valAxisMinVal: 0, valAxisHidden: true, valGridLine: { style: "none" }, dataLabelFormatCode: "0.00", dataLabelPosition: "outEnd", barGapWidthPct: 60 }));
  s.addChart(pres.ChartType.bar, [{ name: "Cost", labels, values: [0.23, 1.8, 1.52, 2.02] }],
    chartBase({ x: 5.1, y: 1.3, w: 4.5, h: 2.9, barDir: "bar", chartColors: [HEX.accent1], title: "Cost per run (USD)",
      valAxisMaxVal: 2.6, valAxisMinVal: 0, valAxisHidden: true, valGridLine: { style: "none" }, dataLabelFormatCode: "$0.00", dataLabelPosition: "outEnd", barGapWidthPct: 60 }));
  T(s, "Precision: team 0.98 · generalists 0.98 · no Skeptic 0.90 · single agent 0.95. Team recall ranged 0.40–0.70 across 3 identical runs, so smaller differences are not claimed. Wall time: team 6.6 min, single agent 1.5 min.",
    { x: 0.5, y: 4.3, w: 9.0, h: 0.75, fontSize: 11, color: C.text1, margin: 0 });
  s.addNotes("The main result on 20 sealed planted bugs. The team proved 58 percent, the single agent 60, and two generalist hunters 70. The single agent cost 23 cents a run against two dollars. Precision was high everywhere; removing the Skeptic dropped it to 0.90. The team's recall varied from 0.40 to 0.70 between identical runs, so we only claim differences bigger than that.");
}

// ---------- 12. Four reasons tested ----------
{
  const s = newSlide("CONTENT", "Results", "The four reasons for multi-agent, tested");
  phase(s, "TEST & EVALUATE");
  const rows = [
    ["Parallel work", "One agent: 1.5 min. Team: 6.6 min. Same recall.", "Not supported", C.accent3],
    ["Context isolation", "humanize (~1.7k lines) fits in one context; the single agent never needed to compact.", "Not tested here", C.accent5],
    ["Specialization", "Tier 1: 2 generalists 0.70 vs the 8–10-hunter team 0.58. Fresh bugs: dropping the specialists kept recall, cost −35%.", "Not supported", C.accent3],
    ["Maker-checker", "Without the Skeptic: precision 0.98 → 0.90, recall 0.58 → 0.67.", "A trade-off", C.accent1],
  ];
  rows.forEach(([r, e, v, col], i) => {
    const y = 1.35 + i * 0.8;
    card(s, 0.5, y, 9.0, 0.7);
    T(s, r, { x: 0.65, y, w: 1.9, h: 0.7, fontSize: 13, bold: true, color: C.text2, margin: 0, valign: "middle" });
    T(s, e, { x: 2.6, y, w: 4.75, h: 0.7, fontSize: 11, color: C.text1, margin: 0, valign: "middle" });
    chip(s, v.toUpperCase(), 9.35, y + 0.22, col, col === C.accent1 ? C.text1 : C.background1, true);
  });
  T(s, "What worked was the part that isn't multi-agent: requiring a script-checked proof. The single agent's proofs passed the same check.",
    { x: 0.5, y: 4.6, w: 9.0, h: 0.5, fontSize: 12, bold: true, color: C.accent2, margin: 0 });
  s.addNotes("Back to the four reasons from the design. Parallel work: not supported, the team was slower. Context isolation: we could not test it, because the library fits in one context. Specialization: not supported, generalists did better. Maker-checker: a real trade-off between precision and recall. The piece that clearly worked was proof checking, and that works with one agent too.");
}

// ---------- 13. Overlap ----------
{
  const s = newSlide("CONTENT", "Results", "Why the team didn't win: hunters read the same code");
  phase(s, "TEST & EVALUATE");
  const two = ["Specialists (team)", "Generalists"];
  s.addChart(pres.ChartType.bar, [{ name: "Duplicates", labels: two, values: [67, 8] }],
    chartBase({ x: 0.4, y: 1.3, w: 2.65, h: 3.0, barDir: "col", chartColors: [HEX.accent3], title: "Duplicate suspects (%)",
      valAxisHidden: true, valGridLine: { style: "none" }, dataLabelFormatCode: "0", dataLabelPosition: "outEnd", valAxisMaxVal: 80, valAxisMinVal: 0, catAxisLabelFontSize: 9 }));
  s.addChart(pres.ChartType.bar, [{ name: "Hunters", labels: two, values: [3.3, 1.0] }],
    chartBase({ x: 3.05, y: 1.3, w: 2.65, h: 3.0, barDir: "col", chartColors: [HEX.accent4], title: "Hunters naming each found bug",
      valAxisHidden: true, valGridLine: { style: "none" }, dataLabelFormatCode: "0.0", dataLabelPosition: "outEnd", valAxisMaxVal: 4, valAxisMinVal: 0, catAxisLabelFontSize: 9 }));
  T(s, bullets([
    "Four specialists (plus a generalist in most runs) read each shard, so two thirds of their output repeated another hunter.",
    "Both designs pointed at about 16 of the 20 bug locations. Generalists did it with almost no overlap, for less money.",
    "The team named the right function for 80% of bugs but proved only 58%. The loss is in proving, not finding, and more hunters can't fix that.",
  ]), { x: 5.8, y: 1.35, w: 3.7, h: 3.65, fontSize: 11.5, color: C.text1, paraSpaceAfter: 8, valign: "top" });
  T(s, "Tier 1, mean of 3 runs. Scored by script (harness/overlap.py) against the revealed answer key, using the grader's location rule (file + function).",
    { x: 0.5, y: 4.45, w: 5.1, h: 0.5, fontSize: 9.5, italic: true, color: C.accent5, margin: 0 });
  s.addNotes("Why didn't the team win? A script scored every hunter's raw suspects against the revealed answer key. Specialists overlapped heavily: 67 percent of suspects were duplicates, and each found bug was named by over three hunters. Generalists on separate halves found as many locations with almost no overlap. And the team located 80 percent of bugs but proved only 58: the bottleneck is proving, so adding finders only adds cost.");
}

// ---------- 13b. Iteration 2 results ----------
{
  const s = newSlide("CONTENT", "Results", "Iteration 2 on unseen bugs: same recall, a third cheaper");
  phase(s, "ITERATE");
  const labels = ["Single agent", "v3 (2 hunters + 2nd prover)", "v2 team (10 hunters)"];
  s.addChart(pres.ChartType.bar, [{ name: "Recall", labels, values: [0.683, 0.717, 0.733] }],
    chartBase({ x: 0.4, y: 1.3, w: 4.6, h: 2.5, barDir: "bar", chartColors: [HEX.accent4], title: "Recall (proven bugs of 20), mean of 3 runs",
      valAxisMaxVal: 1, valAxisMinVal: 0, valAxisHidden: true, valGridLine: { style: "none" }, dataLabelFormatCode: "0.00", dataLabelPosition: "outEnd", barGapWidthPct: 60 }));
  s.addChart(pres.ChartType.bar, [{ name: "Cost", labels, values: [0.21, 1.47, 2.26] }],
    chartBase({ x: 5.1, y: 1.3, w: 4.5, h: 2.5, barDir: "bar", chartColors: [HEX.accent1], title: "Cost per run (USD)",
      valAxisMaxVal: 2.8, valAxisMinVal: 0, valAxisHidden: true, valGridLine: { style: "none" }, dataLabelFormatCode: "$0.00", dataLabelPosition: "outEnd", barGapWidthPct: 60 }));
  T(s, bullets([
    "Overlap replicated: v2's hunters made 72% duplicates, v3's 4%. Both named 17 of the 20 bug locations.",
    "The second prover ran for only 2 suspects in 3 runs and proved neither. On fresh bugs the loss was in finding and triage, not proving: we had assumed the bottleneck from one benchmark.",
  ]), { x: 0.5, y: 3.9, w: 9.0, h: 1.0, fontSize: 11, color: C.text1, paraSpaceAfter: 4, valign: "top" });
  T(s, "Found while analysing: most v2 runs had 4 specialists + 1 generalist per shard (a default-list bug, D-041). Each run records its real list; no number changes.",
    { x: 0.5, y: 4.9, w: 9.0, h: 0.28, fontSize: 9, italic: true, color: C.accent5, margin: 0 });
  s.addNotes("The iteration 2 results, on 20 bugs nobody had seen. Recall: v2 0.73, v3 0.72, the single agent 0.68, all within the spread. Cost: v3 is 35 percent cheaper than v2, and the single agent is about a tenth. The overlap finding repeated: 72 percent duplicates versus 4. But our second prover barely ran: on this benchmark the first prover already proved almost everything that reached it. The lesson is to measure the bottleneck on each problem, not assume it. While analysing this we also found and disclosed a bug: most v2 runs had an extra generalist hunter per shard. Every run recorded its real configuration, so no number changes.");
}

// ---------- 14. Harder tests ----------
{
  const s = newSlide("CONTENT", "Results", "Harder tests: real historical bugs and bug-free code");
  phase(s, "TEST & EVALUATE");
  card(s, 0.5, 1.4, 4.35, 3.0);
  T(s, "Tier 3: 8 real historical bugs", { x: 0.7, y: 1.5, w: 4.0, h: 0.32, fontSize: 13, bold: true, color: C.accent1, margin: 0 });
  T(s, [{ text: "0.17", options: { bold: true, color: C.text2, fontSize: 30, fontFace: "Cambria" } }, { text: "  team recall", options: { fontSize: 12, color: C.text1 } }],
    { x: 0.7, y: 1.95, w: 4.0, h: 0.55, margin: 0, noCheck: true });
  T(s, [{ text: "0.125", options: { bold: true, color: C.text2, fontSize: 30, fontFace: "Cambria" } }, { text: "  single agent recall", options: { fontSize: 12, color: C.text1 } }],
    { x: 0.7, y: 2.55, w: 4.0, h: 0.55, margin: 0, noCheck: true });
  T(s, "Both mostly fail on real regressions (vs ~0.6 on planted one-token bugs). The team is slightly ahead, within the noise: 1 bug = 0.125. Cost $1.53 vs $0.49.",
    { x: 0.7, y: 3.25, w: 4.0, h: 1.05, fontSize: 11, color: C.text1, margin: 0, valign: "top" });
  card(s, 5.15, 1.4, 4.35, 3.0);
  T(s, "Clean control: 3 runs, no bugs", { x: 5.35, y: 1.5, w: 4.0, h: 0.32, fontSize: 13, bold: true, color: C.accent2, margin: 0 });
  ["0", "5", "0"].forEach((n, i) => {
    T(s, n, { x: 5.35 + i * 0.8, y: 1.95, w: 0.65, h: 0.6, shape: S.roundRect, rectRadius: 0.08, fill: { color: n === "0" ? C.accent2 : C.accent1 },
      color: n === "0" ? C.background1 : C.text1, fontSize: 22, bold: true, align: "center", valign: "middle", margin: 0, noCheck: true });
  });
  T(s, "proven alarms per run", { x: 7.8, y: 1.95, w: 1.6, h: 0.6, fontSize: 11, color: C.text1, margin: 0, valign: "middle" });
  T(s, "The 5 are one crash: numbers like 10**400 make five functions raise OverflowError, though their docs promise a string. humanize fixed the same crash in intcomma earlier (#392). The student reviewed them as a real upstream bug, so 0 false alarms.",
    { x: 5.35, y: 2.7, w: 4.0, h: 1.6, fontSize: 11, color: C.text1, margin: 0, valign: "top" });
  T(s, "Real bugs are much harder than planted ones for both systems; the proof check kept false alarms at zero on clean code.",
    { x: 0.5, y: 4.55, w: 9.0, h: 0.5, fontSize: 12, bold: true, color: C.text2, margin: 0 });
  s.addNotes("Two harder tests. On eight real bugs from humanize's history, both systems mostly failed: the team proved one or two, the single agent one. On the unmodified library, two control runs proved nothing; one proved five crashes, all one root cause, huge integers raising OverflowError. Humanize had fixed exactly this crash in another function, so the student classified them as a real bug in the library, not a false alarm. The spec leaves that call to a person, not an AI.");
}

// ---------- 15. Scorecard ----------
{
  const s = newSlide("CONTENT", "Results", "Scorecard: 3 of 5 success criteria met");
  phase(s, "TEST & EVALUATE");
  const rows = [
    ["Precision ≥ 0.9", "Team 0.98 on tier 1", "MET", C.accent2],
    ["Recall ≥ 0.6 on planted bugs", "Tier 1: team 0.58 (0.40–0.70). Fresh set (iteration 2): team 0.73", "NOT MET", C.accent3],
    ["≤ 1 false alarm per clean run", "0, 5, 0 alarms; the 5 reviewed as a real upstream bug", "MET", C.accent2],
    ["Beat the single agent, or explain why not", "Tier 1: tie at 8.7× the cost. Fresh bugs: 0.73 vs 0.68 at 11×. Explained by overlap", "NOT MET", C.accent3],
    ["Every number reproducible", "Seal verifies from a fresh clone; scripts run offline", "MET", C.accent2],
  ];
  rows.forEach(([c, m, v, col], i) => {
    const y = 1.4 + i * 0.7;
    card(s, 0.5, y, 9.0, 0.6);
    T(s, c, { x: 0.65, y, w: 3.3, h: 0.6, fontSize: 12, bold: true, color: C.text1, margin: 0, valign: "middle" });
    T(s, m, { x: 4.0, y, w: 4.0, h: 0.6, fontSize: 11, color: C.text1, margin: 0, valign: "middle" });
    chip(s, v, 8.15, y + 0.17, col);
  });
  T(s, "The criteria were written before any official run and were not changed afterwards.", { x: 0.5, y: 4.95, w: 9.0, h: 0.22, fontSize: 9.5, italic: true, color: C.accent5, margin: 0 });
  s.addNotes("The scorecard against the criteria we set at the start, unchanged since. Precision, clean controls and reproducibility are met. Recall for the team is just under 0.6, and the team did not beat the single agent. The criterion allowed us to explain why not, and the overlap data does that.");
}

// ---------- 16-17. SUMMATIVE: critiques ----------
pres.addSection({ title: "Summative evaluation" });
function critiqueSlide(title, pairs, notes) {
  const s = newSlide("CONTENT", "Summative evaluation", title);
  phase(s, "SUMMATIVE EVALUATION");
  pairs.forEach(([q, a], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.5 + col * 4.6, y = 1.4 + row * 1.85;
    card(s, x, y, 4.4, 1.7);
    T(s, "“" + q + "”", { x: x + 0.15, y: y + 0.1, w: 4.1, h: 0.5, fontSize: 12, bold: true, italic: true, color: C.accent3, margin: 0, valign: "top" });
    T(s, a, { x: x + 0.15, y: y + 0.55, w: 4.1, h: 1.1, fontSize: 10.5, color: C.text1, margin: 0, valign: "top" });
  });
  s.addNotes(notes);
}
critiqueSlide("Critiques a skeptical reviewer would raise (1/2)", [
  ["An AI wrote the grader. Why trust it?", "It is a short Python script with no AI in it, tested on a toy library with known answers. Every grade can be re-run from the committed run folders."],
  ["You picked bugs your agents happen to find.", "A script planted them with a seed fixed by a date rule, and the key was sealed (hash committed) before the first run. Commit times are public."],
  ["The agents could have peeked at the answers.", "Each agent works in a copy outside the repo; a hook blocks outside paths, network and installs and logs every call. We read the single agent's log when it did well: source and docs only."],
  ["The single-agent baseline was set up to lose.", "Same model, tools, sandbox and pre-check, the team's average budget, and an order to cover every module. It tied the team, and that is our main result."],
], "These are the critiques we expect from a reviewer who distrusts AI-written code and AI-run tests. The grader has no AI in it and is tested. The bugs were planted by a seeded script and sealed before any run. The agents were sandboxed and logged, and we audited the surprising run. The baseline was given every advantage the team had, and it won on cost.");
critiqueSlide("Critiques a skeptical reviewer would raise (2/2)", [
  ["Your second iteration did not help.", "Right, and we report it. v3 was tested on freshly sealed bugs with a keep/revert rule committed beforehand. It matched v2 at 35% lower cost but found no more bugs, so our own rule reverted it."],
  ["Three runs per system isn't enough.", "Agreed. Team recall ranged 0.40–0.70 across identical runs, so we claim no difference smaller than that, and every chart shows the range."],
  ["Planted one-token bugs aren't realistic.", "That's why tier 3 uses 8 real historical bugs. Both systems mostly failed there, and we report it."],
  ["Four hunters on the same code was a weak team.", "It was the design the specialization argument predicted would win. We tested the alternative before concluding: 2 generalists matched or beat 8–10 specialists."],
], "Four more. Our second iteration did not raise recall, and we reverted it by a rule written before the runs, instead of tuning until something won. Three runs is few, so we only claim large differences. Planted bugs are easy, which is why we added real historical bugs. And the four-hunter design was not a straw man: it was what the specialization reason predicted, and we measured it against the alternative.");

// ---------- 18. Looking back ----------
pres.addSection({ title: "Closing" });
{
  const s = newSlide("CONTENT", "Closing", "What we could have tried instead");
  phase(s, "LOOKING BACK");
  const ideas = [
    ["Split the work, not the viewpoint", "One hunter per module with no overlap, instead of four personalities reading the same code."],
    ["Measure the bottleneck first", "v3 added a second prover; it barely ran. On fresh bugs the loss was in finding and triage. Measure per problem, then add agents there."],
    ["A codebase too big for one agent", "Test context isolation for real: ~5k+ lines across libraries, where one context runs out."],
    ["Different models per role", "A cheap model to hunt, a strong model to prove and check. Cost was the team's weakest point."],
    ["A truly parallel problem", "Independent research tasks where each agent searches a different source and nothing overlaps."],
    ["Let one agent hire helpers", "Give the single agent the option to spawn subagents only when it decides it needs them."],
  ];
  ideas.forEach(([h, b], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.5 + col * 3.07, y = 1.4 + row * 1.85;
    card(s, x, y, 2.86, 1.7);
    T(s, h, { x: x + 0.15, y: y + 0.12, w: 2.56, h: 0.5, fontSize: 12.5, bold: true, color: C.text2, margin: 0, valign: "top" });
    T(s, b, { x: x + 0.15, y: y + 0.68, w: 2.56, h: 0.95, fontSize: 10.5, color: C.text1, margin: 0, valign: "top" });
  });
  s.addNotes("Looking back, what could we have tried? Mostly, give each agent a different piece of the problem instead of a different personality on the same piece. Spend agents where the bottleneck is, on proving. Test a codebase too big for one context, which is where the lecture says splitting is necessary. Use cheaper models for the easy roles. Or choose a problem that really is parallel, like independent research searches.");
}

// ---------- 19. Lessons (dark) ----------
{
  const s = newSlide("DARK", "Closing");
  chip(s, "LESSONS", 0.6, 0.55, C.accent1, C.text1);
  T(s, "“It seems this is a good lesson that multi agent stuff is mostly unjustified, and the work has to genuinely 100% parallel, like each agent splitting off to do reasearch and do entirely different searches. If many are looking at the same thing in this case, it didn't do much better than just 1.”",
    { x: 0.6, y: 1.0, w: 5.2, h: 1.9, fontSize: 15, italic: true, color: C.background2, fontFace: "Cambria", margin: 0, valign: "top" });
  T(s, "— Marcus Hollimon, PROMPT_LOG entry 032", { x: 0.6, y: 3.0, w: 5.2, h: 0.3, fontSize: 11, color: C.accent5, margin: 0 });
  T(s, bullets([
    "Split the work, not the viewpoint.",
    "Find the bottleneck before adding agents.",
    "Measure against one strong agent first.",
    "Proof beats opinion, with one agent or many.",
  ]), { x: 6.2, y: 1.0, w: 3.3, h: 3.1, fontSize: 13, bold: true, color: C.background1, paraSpaceAfter: 10, valign: "top" });
  T(s, [{ text: "Everything is on the site: runs, proofs, prompts, tokens, decisions.", options: { breakLine: true } }, { text: SITE, options: { color: C.accent1 } }],
    { x: 0.6, y: 4.3, w: 8.9, h: 0.6, fontSize: 12, color: C.background2, margin: 0 });
  s.addNotes("The student's own conclusion, quoted as written. Multi-agent earns its cost when each agent does genuinely different work; several agents on the same code mostly repeat each other. Find the bottleneck before adding agents, and always measure against one strong agent. And the core idea held up: a script-checked proof beats an opinion, whatever number of agents produce it. Every run, proof, prompt and token count is on the site.");
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  const themePath = process.argv[2];
  if (themePath) { const { applyTheme } = require(themePath); await applyTheme(OUT, THEME); }
  else console.log("NOTE: theme colors not applied (pass the path to apply_theme.js)");
  console.log(`wrote ${OUT}: ${slideNo} slides`);
  if (warnings.length) { console.log("FIT WARNINGS:"); warnings.forEach((w) => console.log("  " + w)); }
})();
