# 5-minute talk: practice script

Deck: `Proof-Backed-Bug-Hunt-5min.pdf` (7 slides). The same script is in each slide's speaker notes.
Spoken at a normal pace the slides take about 4½ minutes; the site visits add about 1½.

**The site:** each slide has an "ON THE SITE → page" tag in its top-right corner. After you finish a slide, switch to the browser, show that one thing (10–15 seconds), and come back. The site visits add about 1½ minutes, so the whole thing runs just under 6 minutes. Skipping the two visits marked *optional* brings it to about 5½; if you are told to stop at exactly 5, also keep the Results and Conclusions visits short (just point at the chart).

**Before you start:** open https://marcus-hollimon.github.io/Project-3-Multi-Agent-Experiment/ in a browser and have one tab per page, in this order: Home, Findings, How It Works, Benchmark, Results, Conclusions. Then switching is just Ctrl+Tab, with no typing or loading in front of the class.

**How to practise:** read it aloud once with the script. Then do it again using only the **Key line** for each slide. The orange "In plain words" box on each slide is your backup if you lose your place: just read it out.

---

## 1. Title (about 20 s)
**Key line:** *Does a team of AI agents find more bugs than one agent, if every bug has to be proven?*

🖥 **Site → Home** (~10 s): point at the headline chart (bugs found and cost, team vs one agent). Say: *"Everything I show is on this site."* *(optional)*

> Hi, I'm Marcus. My project asks one question: if you make AI agents prove every bug they report, does a team of agents find more bugs than a single agent? An agent here just means an AI model that has tools, like reading files and running code, and a job. I pointed them at a real Python library called humanize.

## 2. The idea (about 40 s)
**Key line:** *No proof, no bug.*

🖥 **Site → Findings** (~15 s): scroll to **The story of one bug** and click through the steps: a hunter suspects it, a prover writes the test, the skeptic checks it, and the grader runs it on the buggy and the original code. This is the best visit, so keep it.

> The problem: AI code reviewers flag lots of things that aren't really bugs, so developers learn to ignore them. So my rule was: no proof, no bug. An agent has to write a test, a tiny program that checks the code. If that test fails on the broken code and passes on the original, the bug is real. And a plain script checks that, so no AI is grading the AI.

## 3. Team vs one agent (about 40 s)
**Key line:** *Detective squad versus one detective.*

🖥 **Site → How It Works** (~10 s): point at **The pipeline** diagram, then scroll to the **single-agent baseline** box. *(optional)*

> Here's the team. A Python script runs six kinds of agent: one maps the code, about ten hunters look for suspicious spots at the same time, one sorts out repeats, provers write the tests, a skeptic double-checks each proof and can send it back, and one writes the report. To compare, I gave a single agent the same model, the same tools and the same budget, and let it do every job alone. Think detective squad versus one detective.

## 4. A fair test (about 40 s)
**Key line:** *20 hidden bugs, a sealed answer key, graded by a script.*

🖥 **Site → Benchmark** (~10 s): point at **Did we rig the test?**: the seal time comes before the first run time.

> To keep it fair, a script planted 20 small bugs in the library, and the agents didn't know where. I locked the answer key before any official run by publishing its fingerprint, so I couldn't tune anything to it. A script did all the grading, and each system ran three times. Two words you'll hear: recall is how many of the 20 bugs got proven, and precision is how many of the reported bugs were real.

## 5. Results (about 45 s)
**Key line:** *Proof worked; the team didn't win.*

🖥 **Site → Results** (~15 s): point at the **Recall** bars (team and single agent about level), then the **Cost** bars.

> Here's what happened. The proof rule worked: precision was 0.98, so almost every bug the team reported was real. But the team proved 58 percent of the bugs and the single agent proved 60 percent. That's a tie, since the team's own runs ranged from 40 to 70 percent. And the team cost about two dollars a run versus 23 cents. So: proof worked, the team didn't win.

## 6. Why, and what I changed (about 50 s)
**Key line:** *Ten people searching the same room.*

🖥 **Site → Conclusions** (~15 s): scroll to **Why the team didn't beat one agent** (the duplicates chart), then **Iteration 2**.

> Why didn't the team win? I scored every hunter's list with a script: two thirds of the team's suspects were repeats. The specialist hunters were all reading the same code, like ten people searching the same room. I refined it twice. First I told the agents to quote the documentation instead of guessing, which took practice recall from two thirds to all of them, so I kept it. Then I cut the hunters and added a second prover, and tested it on 20 brand-new bugs. Same recall, 35 percent cheaper, but my rule, set in advance, was keep it only if recall goes up, so I reverted it.

## 7. What I learned (about 30 s)
**Key line:** *Proof beats opinion. Split the work, not the viewpoint. Test against one agent first.*

🖥 **Site → Conclusions, top** (~10 s): show **Did we meet our own success criteria?** (3 of 5 met), then end on **The lesson**. Do this before saying *"Thanks."*

> Three takeaways. One: proof beats opinion; that part worked no matter how many agents. Two: split the work, not the viewpoint; agents only help when each one does genuinely different work. Three: always test against one strong agent first, because more agents always cost more. I met 3 of the 5 goals I set at the start, and everything is on the site. Thanks, happy to take questions.

---

## If they ask questions (one-line answers)

| Question | Answer |
|---|---|
| Why didn't the team win? | Its hunters overlapped: two thirds of what they found were repeats. More finders don't help when they search the same place. |
| Couldn't you have just picked bugs your agents find? | No. A script planted them, and the answer key was locked before the first run. The lock is public in the repo. |
| Could the agents have cheated and seen the answers? | Each one worked in a separate copy with no network and no access to the answer key, and every action was logged. |
| Is 3 runs enough? | It's few, so I only claim big differences. The team's runs varied from 0.40 to 0.70, so 0.58 vs 0.60 is a tie. |
| What were the 2 goals you missed? | Recall of at least 0.60 for the team (it got 0.58) and beating the single agent. |
| What were the 3 you met? | Precision of at least 0.9 (0.98), at most one false alarm on bug-free code, and every number reproducible. |
| What about real bugs, not planted ones? | I also tested 8 real bugs from the library's history. Both systems did badly (about 1 of 8). Real bugs are much harder. |
| What would you try next? | Give each agent a different part of the code instead of a different viewpoint on the same part, and test on code too big for one agent. |
| How much did it cost? | About $49 of AI usage across 39 recorded runs. |
