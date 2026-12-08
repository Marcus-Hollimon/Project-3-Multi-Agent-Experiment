// Builds presentation/Proof-Backed-Bug-Hunt-5min.pptx: a 7-slide, 5-minute version of the full deck,
// with a plain-words box on every slide. Numbers are the same committed results as build_deck.js.
// Run:  cd presentation; node build_short.js [path/to/apply_theme.js]
const pptxgen = require("pptxgenjs");

const OUT = "Proof-Backed-Bug-Hunt-5min.pptx";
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
  "REFINE": C.accent2, "ITERATE": C.accent2, "REFINE · ITERATE": C.accent2, "SUMMATIVE EVALUATION": C.accent3, "LOOKING BACK": C.accent5,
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

// "In plain words" box: the same on every content slide, so the listener always has a one-line version.
function plainBox(slide, text, y, h) {
  y = y || 4.05; h = h || 0.95;
  card(slide, 0.5, y, 9.0, h, { fill: C.background1, line: C.accent1, lineW: 1.25 });
  chip(slide, "IN PLAIN WORDS", 0.7, y + h / 2 - 0.13, C.accent1, C.text1);
  T(slide, text, { x: 2.35, y: y + 0.08, w: 7.0, h: h - 0.16, fontSize: 13, color: C.text1, margin: 0, valign: "middle" });
}


// "On the site" cue, top right: tells the presenter (and the room) which site page goes with this slide.
function siteCue(slide, page, dark) {
  chip(slide, "ON THE SITE  →  " + page.toUpperCase(), 9.5, dark ? 0.55 : 0.18, dark ? C.background2 : C.text2, dark ? C.text2 : C.background1, true);
}

// ---------- 1. Title ----------
pres.addSection({ title: "Talk" });
{
  const s = newSlide("DARK", "Talk");
  chip(s, "PROJECT 3 · OPTION 2 · MULTI-AGENT PIPELINE", 0.6, 1.0, C.accent1, C.text1);
  s.addText("Proof-Backed Bug Hunt", { placeholder: "title" });
  T(s, "Can a team of AI agents find more real bugs than one AI agent, if every bug has to be proven?",
    { x: 0.6, y: 2.45, w: 5.4, h: 0.9, fontSize: 17, color: C.background2, margin: 0 });
  T(s, "Marcus Hollimon  ·  December 2026", { x: 0.6, y: 3.85, w: 5.4, h: 0.3, fontSize: 12, color: C.accent5, margin: 0 });
  T(s, SITE, { x: 0.6, y: 4.15, w: 5.4, h: 0.3, fontSize: 11, color: C.accent1, margin: 0 });
  card(s, 6.55, 1.25, 2.95, 2.55, { fill: C.text1, line: C.text1 });
  chip(s, "IN PLAIN WORDS", 6.75, 1.42, C.accent1, C.text1);
  T(s, [
    { text: "AI agent: ", options: { bold: true, color: C.accent1 } },
    { text: "an AI model given tools (read files, run code) and a job to do.", options: { breakLine: true } },
    { text: " ", options: { breakLine: true, fontSize: 6 } },
    { text: "We built a team of them to hunt bugs in a real Python library called humanize." },
  ], { x: 6.75, y: 1.85, w: 2.6, h: 1.85, fontSize: 13, color: C.background2, margin: 0, valign: "top" });
  siteCue(s, "Home", true);
  s.addNotes(`SITE (Home page, ~10 s): open the site's front page. Point at the headline chart: bugs found and cost per run, team vs one agent. Say: everything I show is on this site. Then back to the slides.

SCRIPT (about 20 s): Hi, I'm Marcus. My project asks one question: if you make AI agents prove every bug they report, does a team of agents find more bugs than a single agent? An agent here just means an AI model that has tools, like reading files and running code, and a job. We pointed them at a real Python library called humanize.`);
}

// ---------- 2. The idea ----------
{
  const s = newSlide("CONTENT", "Talk", "The idea: no proof, no bug");
  phase(s, "DESIGN");
  T(s, bullets([
    "AI code reviewers raise lots of false alarms, so people stop listening.",
    "Our rule: an agent can't just say \"this is a bug\". It has to write a test that proves it.",
    "A script, not an AI, checks every proof.",
  ]), { x: 0.5, y: 1.4, w: 4.7, h: 2.5, fontSize: 15, color: C.text1, paraSpaceAfter: 10, valign: "top" });
  card(s, 5.5, 1.4, 4.0, 2.45, { fill: C.text1, line: C.text1 });
  T(s, "the agent's test", { x: 5.7, y: 1.52, w: 3.6, h: 0.3, fontFace: "Courier New", fontSize: 12, color: C.background2, margin: 0 });
  T(s, "on the broken code", { x: 5.7, y: 2.0, w: 2.4, h: 0.32, fontSize: 13, color: C.background2, margin: 0 });
  chip(s, "FAIL", 8.6, 2.03, C.accent3);
  T(s, "on the original code", { x: 5.7, y: 2.5, w: 2.4, h: 0.32, fontSize: 13, color: C.background2, margin: 0 });
  chip(s, "PASS", 8.6, 2.53, C.accent2);
  s.addShape(S.line, { x: 5.7, y: 3.0, w: 3.6, h: 0, line: { color: C.accent5, width: 0.5 } });
  T(s, "Both true  →  a proven bug", { x: 5.7, y: 3.12, w: 3.6, h: 0.5, fontSize: 15, bold: true, color: C.accent1, margin: 0 });
  plainBox(s, "A test is a tiny program that checks the code does what it should. If it fails on the broken code but passes on the original, the bug is real. Opinion out, evidence in.");
  siteCue(s, "Findings");
  s.addNotes(`SITE (Findings, ~15 s): open Findings and scroll to 'The story of one bug'. Click through the steps: a hunter suspects it, a prover writes the test, the skeptic checks it, and the grader runs it on the buggy and the original code. Optional: The Problem page shows the same claims with and without proof.

SCRIPT (about 40 s): The problem: AI code reviewers flag lots of things that aren't really bugs, so developers learn to ignore them. So my rule was: no proof, no bug. An agent has to write a test, a tiny program that checks the code. If that test fails on the broken code and passes on the original, the bug is real. And a plain script checks that, so no AI is grading the AI.`);
}

// ---------- 3. Team vs one ----------
{
  const s = newSlide("CONTENT", "Talk", "Team of agents vs one agent");
  phase(s, "IMPLEMENT");
  T(s, "The team: 6 roles, run by a plain Python script", { x: 0.5, y: 1.3, w: 5.6, h: 0.32, fontSize: 13, bold: true, color: C.text2, margin: 0 });
  const steps = [["Map", "the code"], ["Hunt", "×10 at once"], ["Sort", "remove repeats"], ["Prove", "write tests"], ["Check", "a skeptic"], ["Report", "results"]];
  const bw = 0.86, gap = 0.1;
  steps.forEach(([n, d], i) => {
    const x = 0.5 + i * (bw + gap);
    const col = i === 3 ? C.accent2 : i === 4 ? C.accent3 : C.text2;
    T(s, [{ text: n, options: { bold: true, fontSize: 13, breakLine: true } }, { text: d, options: { fontSize: 9 } }],
      { x, y: 1.75, w: bw, h: 0.8, shape: S.roundRect, rectRadius: 0.08, fill: { color: col }, color: C.background1,
        align: "center", valign: "middle", margin: 0.02, noCheck: true });
  });
  T(s, "Each agent has one job. The checker can send a weak proof back to be fixed.",
    { x: 0.5, y: 2.7, w: 5.6, h: 0.6, fontSize: 12, color: C.text1, margin: 0 });
  card(s, 6.45, 1.3, 3.05, 2.1, { line: C.accent4, lineW: 1.5 });
  T(s, "One agent", { x: 6.65, y: 1.42, w: 2.7, h: 0.32, fontSize: 13, bold: true, color: C.accent4, margin: 0 });
  T(s, bullets(["Same AI model", "Same tools", "Same budget", "Does every job alone"]),
    { x: 6.65, y: 1.82, w: 2.7, h: 1.85, fontSize: 13, color: C.text1, paraSpaceAfter: 4, valign: "top" });
  plainBox(s, "Like a squad of detectives splitting up a case versus one detective doing all of it. The squad costs more, so it has to find more to be worth it.");
  siteCue(s, "How It Works");
  s.addNotes(`SITE (How It Works, ~10 s): open How It Works. Point at 'The pipeline' diagram, then scroll to 'The single-agent baseline' box.

SCRIPT (about 40 s): Here's the team. A Python script runs six kinds of agent: one maps the code, about ten hunters look for suspicious spots at the same time, one sorts out repeats, provers write the tests, a skeptic double-checks each proof and can send it back, and one writes the report. To compare, I gave a single agent the same model, the same tools and the same budget, and let it do every job alone. Think detective squad versus one detective.`);
}

// ---------- 4. Fair test ----------
{
  const s = newSlide("CONTENT", "Talk", "Making it a fair test");
  phase(s, "TEST & EVALUATE");
  const cards = [
    ["20 hidden bugs", "A script planted 20 small bugs in the library. The agents didn't know where.", C.accent1],
    ["Answers sealed", "The answer key was locked (its fingerprint published) before any run, so nothing could be tuned to it.", C.accent4],
    ["Graded by a script", "No AI judge. Each system ran 3 times and every number can be re-run.", C.accent2],
  ];
  cards.forEach(([h, b, col], i) => {
    const x = 0.5 + i * 3.07;
    card(s, x, 1.35, 2.86, 2.15, { line: col, lineW: 1.5 });
    T(s, h, { x: x + 0.15, y: 1.5, w: 2.56, h: 0.38, fontSize: 17, bold: true, color: col, margin: 0 });
    T(s, b, { x: x + 0.15, y: 1.98, w: 2.56, h: 1.45, fontSize: 14, color: C.text1, margin: 0, valign: "top" });
  });
  plainBox(s, [
    { text: "Recall", options: { bold: true } }, { text: " = how many of the 20 bugs got proven (0.60 means 12 of 20).", options: { breakLine: true } },
    { text: "Precision", options: { bold: true } }, { text: " = how many reported bugs were actually real (0.98 = almost all)." },
  ], 3.75, 1.2);
  siteCue(s, "Benchmark");
  s.addNotes(`SITE (Benchmark, ~10 s): open Benchmark. Point at 'Did we rig the test?': the seal was committed before the first agent run, with both times shown.

SCRIPT (about 40 s): To keep it fair, a script planted 20 small bugs in the library, and the agents didn't know where. I locked the answer key before any official run by publishing its fingerprint, so I couldn't tune anything to it. A script did all the grading, and each system ran three times. Two words you'll hear: recall is how many of the 20 bugs got proven, and precision is how many of the reported bugs were real.`);
}

// ---------- 5. Results ----------
{
  const s = newSlide("CONTENT", "Talk", "Results: proof worked, the team didn't win");
  phase(s, "TEST & EVALUATE");
  const stats = [
    ["0.98", "precision", "Almost every reported bug was real. Proof works.", C.accent2],
    [[{ text: "0.58" }, { text: " vs 0.60", options: { fontSize: 22 } }], "recall: team vs one agent", "A tie. Runs varied 0.40 to 0.70.", C.accent4],
    ["$2.02 vs $0.23", "cost per run", "The team cost about 9× more.", C.accent3],
  ];
  stats.forEach(([big, label, sub, col], i) => {
    const x = 0.5 + i * 3.07;
    card(s, x, 1.35, 2.86, 2.3);
    T(s, big, { x: x + 0.15, y: 1.5, w: 2.56, h: 0.8, fontSize: i === 2 ? 26 : 38, bold: true, color: col, fontFace: "Cambria", margin: 0, valign: "middle", noCheck: true });
    T(s, label, { x: x + 0.15, y: 2.38, w: 2.56, h: 0.35, fontSize: 13, bold: true, color: C.text1, margin: 0 });
    T(s, sub, { x: x + 0.15, y: 2.78, w: 2.56, h: 0.75, fontSize: 12.5, color: C.text1, margin: 0, valign: "top" });
  });
  plainBox(s, "Making agents prove their bugs got rid of the false alarms. But a whole team of agents didn't find more bugs than one, and they cost about nine times as much.", 3.9, 1.05);
  siteCue(s, "Results");
  s.addNotes(`SITE (Results, ~15 s): open Results (tier 1 is the default). Point at the Recall bars (team and single agent about the same), then the Cost bars.

SCRIPT (about 45 s): Here's what happened. The proof rule worked: precision was 0.98, so almost every bug the team reported was real, and on code with no planted bugs it raised no false alarms. But the team proved 58 percent of the bugs and the single agent proved 60 percent. That's a tie, since the team's own runs ranged from 40 to 70 percent. And the team cost about two dollars a run versus 23 cents. So: proof worked, the team didn't win.`);
}

// ---------- 6. Why, and what we changed ----------
{
  const s = newSlide("CONTENT", "Talk", "Why, and what I changed");
  phase(s, "REFINE · ITERATE");
  card(s, 0.5, 1.3, 3.0, 2.5);
  T(s, "67%", { x: 0.65, y: 1.4, w: 2.7, h: 0.75, fontSize: 40, bold: true, fontFace: "Cambria", color: C.accent3, margin: 0, noCheck: true });
  T(s, "of the team's suspects were repeats: the hunters read the same code and found the same bugs.",
    { x: 0.65, y: 2.2, w: 2.7, h: 1.5, fontSize: 12.5, color: C.text1, margin: 0, valign: "top" });
  const its = [
    ["Refine (v1 → v2)", "KEPT", C.accent2, "Told agents to quote the docs, not guess. Practice recall 0.67 → 1.0."],
    ["Iterate (v2 → v3)", "REVERTED", C.accent3, "Fewer hunters + a second prover. Tested on 20 new bugs: same recall (0.72 vs 0.73), 35% cheaper. My rule said keep only if recall rises, so it went back."],
  ];
  its.forEach(([h, v, col, b], i) => {
    const y = 1.3 + i * 1.3;
    card(s, 3.7, y, 5.8, 1.18);
    T(s, h, { x: 3.85, y: y + 0.1, w: 3.0, h: 0.32, fontSize: 13, bold: true, color: C.text2, margin: 0 });
    chip(s, v, 9.35, y + 0.12, col, C.background1, true);
    T(s, b, { x: 3.85, y: y + 0.45, w: 5.5, h: 0.68, fontSize: 11.5, color: C.text1, margin: 0, valign: "top" });
  });
  plainBox(s, "It was like ten people searching the same room. Better instructions helped; fewer searchers saved money but didn't find more. I set the keep-or-revert rule before each test.", 4.0, 1.0);
  siteCue(s, "Conclusions");
  s.addNotes(`SITE (Conclusions, ~15 s): open Conclusions. Scroll to 'Why the team didn't beat one agent' (the 67% duplicates), then to 'Iteration 2'. Optional: the Iterations page has the full log.

SCRIPT (about 50 s): Why didn't the team win? I scored every hunter's list with a script: two thirds of the team's suspects were repeats. The specialist hunters were all reading the same code, like ten people searching the same room. I refined it twice. First I told the agents to quote the documentation instead of guessing, which took practice recall from two thirds to all of them, so I kept it. Then I cut the hunters and added a second prover, and tested it on 20 brand-new bugs. Same recall, 35 percent cheaper, but my rule, set in advance, was keep it only if recall goes up, so I reverted it.`);
}

// ---------- 7. Lessons ----------
{
  const s = newSlide("DARK", "Talk");
  chip(s, "WHAT I LEARNED", 0.6, 0.55, C.accent1, C.text1);
  const lessons = [
    ["Proof beats opinion.", "A script-checked test kept false alarms near zero, with one agent or many."],
    ["Split the work, not the viewpoint.", "Agents help when each does different work. Many on the same code mostly repeat each other."],
    ["Test against one strong agent first.", "More agents means more cost. Make them earn it."],
  ];
  lessons.forEach(([h, b], i) => {
    const y = 1.05 + i * 1.0;
    chip(s, String(i + 1), 0.6, y + 0.04, C.accent1, C.text1);
    T(s, h, { x: 1.15, y, w: 8.3, h: 0.36, fontSize: 18, bold: true, color: C.background1, margin: 0 });
    T(s, b, { x: 1.15, y: y + 0.4, w: 8.3, h: 0.45, fontSize: 13, color: C.background2, margin: 0 });
  });
  T(s, "Scorecard: 3 of 5 goals set in advance were met. Every run, proof and decision is on the site:",
    { x: 0.6, y: 4.15, w: 8.9, h: 0.32, fontSize: 12, color: C.background2, margin: 0 });
  T(s, SITE, { x: 0.6, y: 4.5, w: 8.9, h: 0.3, fontSize: 12, color: C.accent1, margin: 0 });
  siteCue(s, "Conclusions", true);
  s.addNotes(`SITE (Conclusions, ~10 s): scroll to the top of Conclusions, 'Did we meet our own success criteria?' (the 3 of 5 met), and end on 'The lesson'.

SCRIPT (about 30 s): Three takeaways. One: proof beats opinion; that part worked no matter how many agents. Two: split the work, not the viewpoint; agents only help when each one does genuinely different work. Three: always test against one strong agent first, because more agents always cost more. I met 3 of the 5 goals I set at the start, and everything is on the site. Thanks, happy to take questions.`);
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  const themePath = process.argv[2];
  if (themePath) { const { applyTheme } = require(themePath); await applyTheme(OUT, THEME); }
  else console.log("NOTE: theme colors not applied (pass the path to apply_theme.js)");
  console.log(`wrote ${OUT}: ${slideNo} slides`);
  if (warnings.length) { console.log("FIT WARNINGS:"); warnings.forEach((w) => console.log("  " + w)); }
})();
