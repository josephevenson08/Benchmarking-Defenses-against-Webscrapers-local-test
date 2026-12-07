# Results folders

Each folder holds one experiment or check: the outputs, the request logs, the tables, and a `manifest.json` or report header with the commit and settings. Folders are never overwritten; a later run gets a new folder.

**The numbers in the report and the poster** come from the clean rerun (Nov 30, commit `c335368`, D130, D131), plus the supplementary runs of (c) on the tarpit (Dec 7, D158).

## Final results

| Folder | What it holds |
|---|---|
| [`rerun-runs`](rerun-runs/) | 48 runs: (a)–(d) on baseline, shuffled, honeypot and poisoned, 3 runs each |
| [`rerun-tarpit`](rerun-tarpit/) | 9 runs: (a), (b) and (d) on the tarpit, robots.txt ignored |
| [`rerun-results`](rerun-results/summary.md) | The results tables for those 57 runs (`results.csv`, `cells.csv`) |
| [`rerun-user-cost`](rerun-user-cost/report.md) | Cost to visitors for each defense: Lighthouse, SSIM and pixel difference, reading order, axe-core, HTML size, seconds of fake values |
| [`rerun-comparison`](rerun-comparison/comparison.md) | The three measures (accuracy, detection, cost) and the two charts, for the 57 runs |
| [`rerun-cross-check`](rerun-cross-check/report.md) | Independent recount from the raw files: 936 of 936 checks agree |
| `2026-11-30-test1`, `-test3`, `-test4`, `-test5`, `-test6`, `-test7`, `-test7-model` | Tests 1 and 3–7 at the rerun's commit; all pass (Test 4's by-eye part: see `2026-11-10-test4`) |
| [`2026-11-30-false-positive`](2026-11-30-false-positive/report.md) | 20 simulated visitors per trap: honeypot 0 of 20, tarpit 15 of 20 |

## Supplementary check: (c) on the tarpit (Dec 7)

| Folder | What it holds |
|---|---|
| [`2026-12-07-c-tarpit`](2026-12-07-c-tarpit/summary.md) | 3 runs of (c) on the tarpit, robots.txt ignored (commit `6533dd7`, no code change since the rerun) |
| [`2026-12-07-c-tarpit-results`](2026-12-07-c-tarpit-results/summary.md) | Their results table: 70/70 each run, 5 maze pages, 10.1 s trapped, entered 3 of 3 |
| [`2026-12-07-results-all`](2026-12-07-results-all/summary.md) | The tables for all 60 runs (the rerun's 57 plus these 3) |
| [`2026-12-07-comparison`](2026-12-07-comparison/comparison.md) | The three measures and the two charts for all 60 runs |
| [`2026-12-07-c-tarpit-cross-check`](2026-12-07-c-tarpit-cross-check/report.md) | Independent recount of the 60 runs: 856 of 856 checks agree (no user-cost checks) |

## The original runs (Nov 18–27), which the rerun reproduced

| Folder | What it holds |
|---|---|
| [`2026-11-18-experiment`](2026-11-18-experiment/summary.md) | (a) and (b) on baseline, shuffled and honeypot (the Essential runs) |
| [`2026-11-18-c-baseline`](2026-11-18-c-baseline/summary.md) | (c)'s baseline check: 70/70 in 3 runs |
| [`2026-11-18-c-all`](2026-11-18-c-all/summary.md) | (c) on baseline, shuffled and honeypot |
| `2026-11-18-c-defended` | (c)'s first attempt on the defended sites. It crashed on the trap page, so these runs don't count; the fix is in `8e361f3` (D86, D87) |
| [`2026-11-20-d-all`](2026-11-20-d-all/summary.md) | (d) on baseline, shuffled and honeypot |
| [`2026-11-23-poisoned-2`](2026-11-23-poisoned-2/summary.md) | (a)–(d) on poisoned (an earlier attempt had a draft without the swap and isn't kept, D111) |
| [`2026-11-25-tarpit`](2026-11-25-tarpit/summary.md) | (a), (b) and (d) on the tarpit, robots.txt ignored |
| [`2026-11-25-results-all`](2026-11-25-results-all/summary.md) | Tables for the 57 original runs |
| [`2026-11-25-user-cost-full`](2026-11-25-user-cost-full/report.md) | Cost to visitors with all four defenses |
| [`2026-11-25-cross-check`](2026-11-25-cross-check/report.md) | Recount of the 57 original runs: 942 of 942 agree |
| [`2026-11-25-comparison`](2026-11-25-comparison/comparison.md), [`2026-11-27-comparison`](2026-11-27-comparison/comparison.md) | The three measures for the original runs (Nov 27 adds the false-positive check) |
| `2026-11-25-test6`, `2026-11-27-test3`, `2026-11-27-test7-model`, `2026-11-27-false-positive-cloud` | Checks for the tarpit, (d) and poisoning in Test 3, (c)'s fake-model test, and the first false-positive run (in the cloud) |

## Earlier milestones and working results

| Folder | What it holds |
|---|---|
| [`2026-10-30-check2`](2026-10-30-check2/) | Milestone 1, Check 2: (a) 70/70 on baseline in 3 runs, with a hand count |
| [`2026-11-06-b-baseline`](2026-11-06-b-baseline/) | (b)'s first baseline run |
| `2026-11-10-test4`, `2026-11-10-test6`, `2026-11-11-test1`, `2026-11-11-test3` | Milestone 2 checks. Test 4's by-eye check (10 of 10 pairs alike) is here |
| [`2026-11-17-model-timing`](2026-11-17-model-timing/report.md) | Timing three local models; `llama3.2:3b` chosen for (c) (D75) |
| `2026-11-20-results`, `2026-11-20-results-all`, `2026-11-20-cross-check`, `2026-11-20-user-cost`, `2026-11-20-user-cost-full`, `2026-11-20-test7`, `2026-11-20-figures` | Milestone 3 (Nov 20): results with 27 and then 36 runs, the first recount (541 checks), the first user cost, Test 7 and the first figures |
| `2026-11-23-results-all`, `2026-11-23-cross-check`, `2026-11-23-user-cost-full-2`, `2026-11-23-test5`, `2026-11-23-figures`, `2026-11-23-metric-graphs` | With poisoning added (48 runs; recount 734 of 734), Test 5, and the graphs for the Nov 23 scrum meeting |

Superseded folders are kept so that every number reported along the way can be traced. The chat-keeper (`Claude-chat-keeper.md`) records why each was made, by decision ID.
