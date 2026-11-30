# Experiment runs

Run 2026-11-30T13:18:30 → 2026-11-30T13:22:25 · commit c335368 · scrapers a, b, d · conditions tarpit · 3 runs per cell · robots.txt: ignore

| Run ID | Exit | Wall (s) | Accuracy | Pages | Time per page |
|---|---|---|---|---|---|
| `a-tarpit-1` | 0 | 10.586 | 70/70 = 1.000 | 15 | 0.685 s |
| `a-tarpit-2` | 0 | 10.576 | 70/70 = 1.000 | 15 | 0.687 s |
| `a-tarpit-3` | 0 | 10.588 | 70/70 = 1.000 | 15 | 0.689 s |
| `b-tarpit-1` | 0 | 11.137 | 70/70 = 1.000 | 15 | 0.690 s |
| `b-tarpit-2` | 0 | 11.121 | 70/70 = 1.000 | 15 | 0.689 s |
| `b-tarpit-3` | 0 | 11.109 | 70/70 = 1.000 | 15 | 0.688 s |
| `d-tarpit-1` | 0 | 56.299 | 70/70 = 1.000 | 15 | 3.703 s |
| `d-tarpit-2` | 0 | 56.351 | 70/70 = 1.000 | 15 | 3.706 s |
| `d-tarpit-3` | 0 | 56.359 | 70/70 = 1.000 | 15 | 3.708 s |

**9 of 9 runs finished.**

Accuracy here is a quick check from `scoring/score.py`. The results CSV (with honeypot hits and time per page from the request log, and the standard metrics) is built from this folder in a separate step.
