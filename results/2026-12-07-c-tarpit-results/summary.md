# Results

3 runs from: `results/2026-12-07-c-tarpit`.
Definitions: `scoring/results.py` and `docs/metrics-plan.md`.

| Scraper | Condition | Correct per run | Recall (min–max) | Precision | F1 | ESR | Reduction | Verdict | Honeypot detection | Time per page |
|---|---|---|---|---|---|---|---|---|---|---|
| (c) | tarpit | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | — | no baseline | 0.00 | 3.952 s |

Tarpit (§1 item 5): maze requests per run, from the request log.

| Scraper | Site | robots.txt | Maze pages per run | Seconds trapped per run | Server ms per maze request | Entered |
|---|---|---|---|---|---|---|
| (c) | tarpit | ignore | 5 5 5 | 10.1 10.1 10.1 | 2010 | 3 of 3 runs |

Failed runs (scored as finding nothing): none.
Runs whose request log shows a different page count from their output: none.
