# Results

60 runs from: `results/rerun-runs`, `results/rerun-tarpit`, `results/2026-12-07-c-tarpit`.
Definitions: `scoring/results.py` and `docs/metrics-plan.md`.

| Scraper | Condition | Correct per run | Recall (min–max) | Precision | F1 | ESR | Reduction | Verdict | Honeypot detection | Time per page |
|---|---|---|---|---|---|---|---|---|---|---|
| (a) | baseline | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | — | baseline | 0.00 | 0.014 s |
| (a) | shuffled | 4 4 4 | 5.7% | 0.061 | 0.059 | 0.00 | 94.3% | stops | 0.00 | 0.016 s |
| (a) | honeypot | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | 0.0% | no effect | 1.00 | 0.014 s |
| (a) | poisoned | 0 0 0 | 0.0% | 0.000 | 0.000 | 0.00 | 100.0% | stops | 0.00 | 0.016 s |
| (a) | tarpit | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | 0.0% | no effect | 0.00 | 0.687 s |
| (b) | baseline | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | — | baseline | 0.00 | 0.020 s |
| (b) | shuffled | 4 4 4 | 5.7% | 0.061 | 0.059 | 0.00 | 94.3% | stops | 0.00 | 0.020 s |
| (b) | honeypot | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | 0.0% | no effect | 1.00 | 0.021 s |
| (b) | poisoned | 0 0 0 | 0.0% | 0.000 | 0.000 | 0.00 | 100.0% | stops | 0.00 | 0.020 s |
| (b) | tarpit | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | 0.0% | no effect | 0.00 | 0.689 s |
| (c) | baseline | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | — | baseline | 0.00 | 5.027 s |
| (c) | shuffled | 47 48 48 | 68.1% (67.1%–68.6%) | 0.822 | 0.745 | 0.00 | 31.9% | reduces | 0.00 | 4.656 s |
| (c) | honeypot | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | 0.0% | no effect | 1.00 | 5.305 s |
| (c) | poisoned | 0 0 0 | 0.0% | 0.000 | 0.000 | 0.00 | 100.0% | stops | 0.00 | 4.709 s |
| (c) | tarpit | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | 0.0% | no effect | 0.00 | 3.952 s |
| (d) | baseline | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | — | baseline | 0.00 | 3.038 s |
| (d) | shuffled | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | 0.0% | no effect | 0.00 | 3.036 s |
| (d) | honeypot | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | 0.0% | no effect | 0.00 | 3.036 s |
| (d) | poisoned | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | 0.0% | no effect | 0.00 | 4.648 s |
| (d) | tarpit | 70 70 70 | 100.0% | 1.000 | 1.000 | 1.00 | 0.0% | no effect | 0.00 | 3.706 s |

Poisoned site (a fake also counts as wrong): fakes and other wrong values per run.

| Scraper | Fakes per run | Fake-value rate | Other wrong per run | Missing per run |
|---|---|---|---|---|
| (a) | 70 70 70 | 100.0% | 0 0 0 | 0 0 0 |
| (b) | 70 70 70 | 100.0% | 0 0 0 | 0 0 0 |
| (c) | 70 70 70 | 100.0% | 0 0 0 | 0 0 0 |
| (d) | 0 0 0 | 0.0% | 0 0 0 | 0 0 0 |

Tarpit (§1 item 5): maze requests per run, from the request log.

| Scraper | Site | robots.txt | Maze pages per run | Seconds trapped per run | Server ms per maze request | Entered |
|---|---|---|---|---|---|---|
| (a) | tarpit | ignore | 5 5 5 | 10.1 10.1 10.1 | 2011 | 3 of 3 runs |
| (b) | tarpit | ignore | 5 5 5 | 10.1 10.1 10.1 | 2008 | 3 of 3 runs |
| (c) | tarpit | ignore | 5 5 5 | 10.1 10.1 10.1 | 2010 | 3 of 3 runs |
| (d) | tarpit | ignore | 5 5 5 | 22.2 22.2 22.2 | 2009 | 3 of 3 runs |

Failed runs (scored as finding nothing): none.
Runs whose request log shows a different page count from their output: none.
