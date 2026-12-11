# Final report and poster: strict checklist

This checklist is for the section-by-section critique. **Part P, the professor's outline, comes first.** Every item is something the report and poster must match: the midterm plan, the course's final-project handout, or the recorded results. Each item is marked **Pass**, **Fix** (present but wrong or unclear) or **Missing**.

Sources:
- **The midterm:** *Project Midterm Deliverable: Architecture, Design, and Evaluation Plan*. The § numbers below are the midterm's sections, as the chat-keeper quotes them; check them against your own copy.
- **The handout:** the final-project handout.
- **The results:** `results/rerun-*` (Nov 30) and `results/2026-12-07-*`.

> **Status (Dec 11):** the report is final (D174): the author's full Word text, with its LaTeX source in `report/main.tex`. Gap 5 below (the LaTeX source) is resolved. The author finalized the report with gaps 1–4 as they stand, and chose the full length over the handout's "about 2 pages" (R1).

## P. The professor's outline (poster and report): checked first

This outline came with the poster instructions, and it appears again in the final handout as "Report Outline", so it applies to both. Below, each item is checked against the final poster (the Dec 7 PPTX, typo fixed).

| ID | The professor's outline asks for | Poster now | Verdict |
|---|---|---|---|
| P1 | A descriptive title; if the system has a name, pair it with a description; **subtitle "Web Technologies Fall 2026"** | "Which Page Defenses Stop Which Web Scrapers?", with the description line and then "Web Technologies Fall 2026" | Pass |
| P2 | **Main finding near the top** | The orange banner, beside the 4 / 4 / 57 / 70 chips | Pass. Switch to the clearer wording, "hide the data / catch the scraper" (Turn 570) |
| P3 | **Problem and goal (required):** who faces it, why it matters, what success looks like | Section 1: Key terms, Who is this for, Why it matters, What is the Goal, Success Criteria | Pass. Optionally cite the midterm [5] on the goal |
| P4 | **Approach** section with a heading that **names the approach** (not "Solution") | "2 · A test site with 70 known answers" | Pass |
| P5 | A labeled diagram, a screenshot sequence or a worked example | Fig. 1 (flow), Fig. 2 (four scrapers), Fig. 3 (what a visitor sees vs. what scraper (a) reads) | Pass. The reviewer called Fig. 3 the best explanation |
| P6 | **One design decision**, the **course concept** behind it, and what was **built vs. reused** | "Key decision: scramble the HTML, keep the page"; "From lecture (floats and document flow)"; Fig. 1's caption lists reused vs. built | Pass |
| P7 | **Results and evidence get the most space:** what was built or investigated, **how it was tested**, what happened | Section 3 is the largest, with the "Tested / How" line, Figs. 4–6 and Table 2 | Pass |
| P8 | A graph, table or annotated screenshot; **if you claim an improvement, identify the comparison** | The heading says "each compared with the same scraper on the undefended site" | Pass |
| P9 | **Takeaway:** the main finding and its limitations; one specific next change; an unexpected result or failed test | Takeaway (one skill per defense, hidden costs, recommendations, next change); section 5 (Unexpected, Downside, five Limitations) | Pass |
| P10 | **References:** credit outside sources, **datasets and images** | [1]–[6] plus the Tools and Data & images line (site data invented, figures from own results, SLU logo from the template) | Pass |
| P11 | **Caption each visual with what readers should notice** | Figs. 2–6 and Table 2 do. **Fig. 1** lists built/reused but no "notice"; **Table 1** only describes; Fig. 3's caption has no final period | **Fix** (Fig. 1, Table 1) |
| P12 | Short paragraphs; **give visuals more space than text** | Six figures and two tables, but sections 1, 4 and 5 are text-heavy | Borderline. The reviewer said it reads in 10 seconds, so it's acceptable |
| P13 | A classmate or faculty member can explain the problem, what was built, what was learned | Confirmed by the reviewer's feedback ("clear in 10 seconds") | Pass |
| P14 | Visuals read correctly at a glance | **Fig. 5:** "Protection (%)" mixes data hidden with runs caught, and 0% can look good | **Fix:** label each group of bars "(data hidden)" or "(runs caught)"; y-axis "Success (%), higher = better" |
| P15 | 36 × 48 in; submit the **PDF and PPTX** | 48 × 36 in, one slide; both files on GitHub | Pass |

**Tie to the midterm on the poster:** it cites the midterm [5] only in Limitations and the next change. "Each is fully beaten by one skill" *is* the midterm's capability-matching hypothesis, but the poster never says so. A cheap fix is to add "as my midterm predicted [5]" after it in the Takeaway.

## A. The midterm is the spine (every section must trace back to it)

| ID | The midterm says | What the report and poster must show |
|---|---|---|
| M1 | **Research question:** which of four page-level defenses (DOM shuffling, honeypot links, live DOM poisoning, an optional tarpit) stop which of four scrapers, and what each costs real visitors in speed, visual fidelity and accessibility | Stated once, near the top, and **answered explicitly** in the results |
| M2 | **Hypothesis: capability matching.** A defense lowers a scraper's accuracy only if the scraper lacks the capability the defense targets (§4) | Named, and the results say whether it held |
| M3 | **H1, shuffling:** lowers (a), (b); not (d); (c) uncertain | Checked against the results: (a), (b) 5.7%; (d) 100%; (c) 68.1%, reduces |
| M4 | **H2, poisoning:** lowers (a), (b), (c); not (d) | Checked: (a)–(c) 0%, all fakes; (d) 100% |
| M5 | **H3, honeypot:** accuracy unchanged; catches (a), (b), (c), never (d) | Checked: 100% accuracy; 3 of 3 for (a)–(c), 0 of 3 for (d) |
| M6 | **H4, shuffling's cost:** the page looks the same, but the reading order breaks, and axe-core says nothing | Checked: 0% of pixels changed; 70 of 70 fields out of order; 0 violations |
| M7 | **H5:** no single defense stops every scraper | Checked: (d) beats three defenses; scrapers that obey robots.txt avoid the tarpit |
| M8 | **Five tasks and priorities (§1):** 1–2 Essential, 3–4 Ambitious, 5 If time permits, each with a "Done when" | Table of all five, with the original priority, honest status (task 4 is **Half**) and evidence |
| M9 | **Design (§2):** 10 pages and 70 fields; Express server with a request logger; scrapers (a)–(e); one extraction rule shared by (a), (b), (d); the four defense designs | The diagram and trace match this design; anything changed is labelled as changed |
| M10 | **Metrics and decision rules (§4):** accuracy (correct ÷ 70); "stops" below 10%; "reduces" beyond the baseline's spread; mean of 3 runs; no significance claims; a baseline gate of at least 90%; fake-value rate; honeypot hits; time per page; user cost | The verdict words (stops, reduces, no effect) are used exactly as defined; the 3 runs and the baseline gate are stated; **no** claim of statistical significance |
| M11 | **Tests 1–7 (§5)** | At least four reported with input, expected and observed; numbered as in the midterm |
| M12 | **The grid (§5):** 19 cells × 3 runs = 57 | "57 runs" everywhere; the 3 (c) tarpit runs always called *later* or *supplementary* |
| M13 | **Scope (§1, §4):** local and synthetic; no real sites; no personal data | Stated (references or limitations) |
| M14 | **Schedule (§7):** cut-lines on Nov 17 and Dec 1 | (e) is described as dropped **at the Dec 1 cut-line**, not as failed |
| M15 | **AI-use split (§2, §7)** | The disclosure matches it **and** names the deviations: Claude wrote scraper (d) (D99) and `poisoned.js` (D110), some tarpit lines (D119), and drafted the report and poster (D132, D135) |

## B. Changes from the midterm must be labelled as changes, never as the plan

| ID | Change | How it must be described |
|---|---|---|
| C1 | (c) and (d) built first; comparable metrics added (Nov 16 scrum, D66–D71) | "The most important change" in section 1, with the reason (the instructor's direction) |
| C2 | The report uses three measures: accuracy, detection, cost (D118) | Fine to use; don't present them as the midterm's metric list |
| C3 | Tarpit started before its gate (D106) | The task 5 row is "Done"; don't claim it was always planned this way |
| C4 | Scraper (e) dropped (D128) | "Dropped at the Dec 1 cut-line; its parts of H1 and H2 are untested" |
| C5 | The supplementary (c) tarpit runs (D158) | "Run later (Dec 7)", outside the 57 |

### B2. Wording: what the midterm said, what changed, and what the poster and report now say

The midterm keeps its original wording. The poster and report use the final wording, and **say once that it changed**, so that a reader holding the midterm isn't confused.

| Midterm wording | What changed (when, decision, why) | Final wording (poster and report) |
|---|---|---|
| "four scrapers **of increasing capability**" | Each scraper has abilities the others lack; they are not a ladder (Dec 7, D154) | "4 scrapers", each with the **skills** it has |
| Five scrapers, (a)–(e) | Vision scraper (e) dropped at the **Dec 1 cut-line**: too slow on the CPU-only laptop (D128) | "4 scrapers"; (e) appears only as **dropped** (Table 1 task 4 "Half"; Fig. 1 in grey) |
| Ambitious order: poisoning and (d), then (c) and (e) | Nov 16 scrum: build **(c) and (d) first** (D66, D67) | "Most important change" (report section 1) |
| "an **optional** tarpit" (If time permits, gated) | Started early by choice (D106); done Nov 25 (D122) | "4 defenses"; tarpit task "Done" |
| Tarpit runs for (a), (b), (d) | (c) added later, Dec 7 (D158) | "57 runs, **plus 3 later runs of (c)** on the tarpit"; "*Run later (Dec 7)" |
| Metrics: accuracy, fake-value rate, **honeypot hits**, time per page, user cost | Nov 16: standard metrics added (D68–D71); Nov 23: the report leads with **three measures** (D118) | **fields right** (accuracy); **caught, x of 3 runs** (honeypot hits → detection rate); **cost to visitors**; time per page stays as Fig. 6 ("skills cost time") |
| (no false-positive check) | Added after the scrum (D68, D123) | "**test visitors trapped**" (0 of 20; 15 of 20) |
| User cost: pixel difference, Lighthouse, axe-core, reading order | SSIM added (D71); seconds of fakes on screen measured (D114) | "**how the page looks**" (0% of pixels changed, SSIM ≥ 0.999); "fake values shown 2.03 s" |
| "baseline" | Same thing, but plainer for the poster | "**undefended site**"; where "baseline" stays (Fig. 4), define it once: "baseline (the undefended site)" |
| Hypothesis: "**capability matching**" | Unchanged | "each defense is beaten by **one skill**". Say once that this is the midterm's hypothesis [5] |
| H5: "no single defense stops every scraper" | Unchanged | The main finding |
| "stops" (under 10%), "reduces" | Unchanged; "**caught**" added for the traps (D118) | stops / reduces / no effect; caught |
| Midterm AI split: Joseph writes (d) and the defenses | Claude wrote (d) (D99) and `poisoned.js` (D110), and drafted the report and poster (D132, D135) | AI-use line (poster), "How did you use LLMs?" (report), README |
| Due Dec 10; tag by Dec 8 | Handout: poster session Dec 10; the rest due **Dec 12** | README, Milestone 4 |

**Where each change is stated, so readers can connect it to the midterm:**
- **Report:** section 1's "most important change" (the reorder, (e) dropped, poisoning and the tarpit built); Table 1's status column; Fig. 1's orange and grey parts.
- **Poster:** "plus 3 later runs of (c)". Nothing else says what changed, so **add one line**: *"Changed from my midterm plan [5]: (c) and (d) were built first after instructor feedback, and the vision scraper (e) was dropped (too slow on a CPU)."*

## C. The handout's requirements (report)

| ID | Requirement |
|---|---|
| R1 | About 2 pages, plus an optional appendix (figures and tables) and references; PDF **and LaTeX source** and figures |
| R2 | Four headings only: What I built · How my code works · How I know it works · What I learned |
| R3 | §1: title, track, objective; a compact table of the five tasks (priority, status, evidence); the most important change and why |
| R4 | §2: one **updated midterm diagram**; one central operation traced through **actual files and functions**; a code excerpt that makes a decision; the rule in your own words, why, what a library handles, and one boundary or failure case |
| R5 | §3: four or more tests (normal, boundary or invalid, failure) with input, expected and observed, including failed tests; Blue Track: **one** figure or table comparing conditions; what varied, what stayed fixed, run counts, the conclusion, unexpected results |
| R6 | §4: one limitation **and how it affects the conclusion**; the next change; AI disclosure with one output checked, corrected or rejected, and **how it was verified** |
| R7 | "How did you use LLMs?" is **one short paragraph**: tools, what they were asked for, one example, keep/change/reject and why, how it was checked, **file and function** |
| R8 | Outline: the subtitle "Web Technologies Fall 2026"; the main finding near the top; every caption says **what to notice**; feedback from the poster session included; tools, data and images credited |

## D. Evidence and consistency (applies to every section)

| ID | Rule |
|---|---|
| E1 | Every number matches the results and the poster (57 runs; 5.7%, 68.1%, 0%, 100%; 3 of 3; 2.03 s; 15 of 20; 0 of 20; 936/936; 18 of 19) |
| E2 | The same words mean the same thing everywhere: **stops** / **reduces** / **no effect** (accuracy); **caught** (traps); **hide the data** / **catch the scraper** |
| E3 | Citations come only from the midterm's references and the papers you read: [1]–[6] as on the poster. Nothing added by AI |
| E4 | Scraper names are consistent: (a) raw HTML, (b) browser, (c) LLM, (d) adaptive |
| E5 | Nothing is overclaimed: no "proves", no general claims about real sites; one site, one model, 3 runs |

## Gaps already found (Dec 8)

1. **M2–M7:** the 2-page report states the conclusion but never names the midterm's hypotheses or says "H1–H5 held". This is the main gap in tying it to the midterm.
2. **M10:** time per page (a midterm metric) is on the poster (Fig. 6) but not in the report. Neither the baseline gate (at least 90%) nor "no significance tests" is stated as a midterm rule.
3. **M1:** the report's research question drops the midterm's "optional" tarpit and "of increasing capability". That's fine if intended, since the scrapers aren't a ladder (D154), but say it's adapted.
4. **M8:** the five task names were rebuilt from the log; check them against midterm §1.
5. **R1:** the LaTeX source is still needed.
