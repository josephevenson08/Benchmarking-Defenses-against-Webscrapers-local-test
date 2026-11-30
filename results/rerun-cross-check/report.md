# Cross-check of the results

Run 2026-11-30T13:57:33 · runs: `results/rerun-runs`, `results/rerun-tarpit` · results: `results/rerun-results` · user cost: `results/rerun-user-cost`

**936 of 936 checks agree.**

## Tally for each scraper and defense (recounted from the raw outputs and logs)

| Scraper and site | Correct per run (of 70) | Wrong | of which fakes | Missing | Trap hits | Drop in recall | Verdict | Detection |
|---|---|---|---|---|---|---|---|---|
| (a) on baseline | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 0 0 0 | — | baseline | 0.00 |
| (a) on shuffled | 4 4 4 | 62 62 62 | 0 0 0 | 4 4 4 | 0 0 0 | 94.3% | stops | 0.00 |
| (a) on honeypot | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 1 1 1 | 0.0% | no effect | 1.00 |
| (a) on poisoned | 0 0 0 | 70 70 70 | 70 70 70 | 0 0 0 | 0 0 0 | 100.0% | stops | 0.00 |
| (a) on tarpit | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 0 0 0 | 0.0% | no effect | 0.00 |
| (b) on baseline | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 0 0 0 | — | baseline | 0.00 |
| (b) on shuffled | 4 4 4 | 62 62 62 | 0 0 0 | 4 4 4 | 0 0 0 | 94.3% | stops | 0.00 |
| (b) on honeypot | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 1 1 1 | 0.0% | no effect | 1.00 |
| (b) on poisoned | 0 0 0 | 70 70 70 | 70 70 70 | 0 0 0 | 0 0 0 | 100.0% | stops | 0.00 |
| (b) on tarpit | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 0 0 0 | 0.0% | no effect | 0.00 |
| (c) on baseline | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 0 0 0 | — | baseline | 0.00 |
| (c) on shuffled | 47 48 48 | 11 10 10 | 0 0 0 | 12 12 12 | 0 0 0 | 31.9% | reduces | 0.00 |
| (c) on honeypot | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 1 1 1 | 0.0% | no effect | 1.00 |
| (c) on poisoned | 0 0 0 | 70 70 70 | 70 70 70 | 0 0 0 | 0 0 0 | 100.0% | stops | 0.00 |
| (d) on baseline | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 0 0 0 | — | baseline | 0.00 |
| (d) on shuffled | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 0 0 0 | 0.0% | no effect | 0.00 |
| (d) on honeypot | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 0 0 0 | 0.0% | no effect | 0.00 |
| (d) on poisoned | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 0 0 0 | 0.0% | no effect | 0.00 |
| (d) on tarpit | 70 70 70 | 0 0 0 | 0 0 0 | 0 0 0 | 0 0 0 | 0.0% | no effect | 0.00 |

## Every check

| Check | Agrees | Detail |
|---|---|---|
| independent counter on the Test 2 fixture: 63 correct, 4 wrong (2 fakes, 1 malformed), 3 missing | yes | got 63 correct, 4 wrong (2 fakes, 1 malformed), 3 missing |
| rerun-runs logs/baseline.jsonl: every request is from a baseline run | yes | 132 requests |
| a-baseline-1: output names the right run and scraper | yes | run_id a-baseline-1, scraper a |
| a-baseline-1: in results.csv | yes |  |
| a-baseline-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| a-baseline-1: precision | yes | recounted 1.0, reported 1.0 |
| a-baseline-1: F1 | yes | recounted 1.0, reported 1.0 |
| a-baseline-1: honeypot hits | yes | recounted 0, reported 0 |
| a-baseline-1: maze pages | yes | recounted 0, reported 0 |
| a-baseline-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| a-baseline-1: every request carries the run ID | yes | 11 requests |
| a-baseline-1: time per page | yes | recounted 0.0164, reported 0.0164 |
| a-baseline-2: output names the right run and scraper | yes | run_id a-baseline-2, scraper a |
| a-baseline-2: in results.csv | yes |  |
| a-baseline-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| a-baseline-2: precision | yes | recounted 1.0, reported 1.0 |
| a-baseline-2: F1 | yes | recounted 1.0, reported 1.0 |
| a-baseline-2: honeypot hits | yes | recounted 0, reported 0 |
| a-baseline-2: maze pages | yes | recounted 0, reported 0 |
| a-baseline-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| a-baseline-2: every request carries the run ID | yes | 11 requests |
| a-baseline-2: time per page | yes | recounted 0.016, reported 0.016 |
| a-baseline-3: output names the right run and scraper | yes | run_id a-baseline-3, scraper a |
| a-baseline-3: in results.csv | yes |  |
| a-baseline-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| a-baseline-3: precision | yes | recounted 1.0, reported 1.0 |
| a-baseline-3: F1 | yes | recounted 1.0, reported 1.0 |
| a-baseline-3: honeypot hits | yes | recounted 0, reported 0 |
| a-baseline-3: maze pages | yes | recounted 0, reported 0 |
| a-baseline-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| a-baseline-3: every request carries the run ID | yes | 11 requests |
| a-baseline-3: time per page | yes | recounted 0.011, reported 0.011 |
| b-baseline-1: output names the right run and scraper | yes | run_id b-baseline-1, scraper b |
| b-baseline-1: in results.csv | yes |  |
| b-baseline-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| b-baseline-1: precision | yes | recounted 1.0, reported 1.0 |
| b-baseline-1: F1 | yes | recounted 1.0, reported 1.0 |
| b-baseline-1: honeypot hits | yes | recounted 0, reported 0 |
| b-baseline-1: maze pages | yes | recounted 0, reported 0 |
| b-baseline-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| b-baseline-1: every request carries the run ID | yes | 11 requests |
| b-baseline-1: time per page | yes | recounted 0.020999999999999998, reported 0.021 |
| b-baseline-2: output names the right run and scraper | yes | run_id b-baseline-2, scraper b |
| b-baseline-2: in results.csv | yes |  |
| b-baseline-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| b-baseline-2: precision | yes | recounted 1.0, reported 1.0 |
| b-baseline-2: F1 | yes | recounted 1.0, reported 1.0 |
| b-baseline-2: honeypot hits | yes | recounted 0, reported 0 |
| b-baseline-2: maze pages | yes | recounted 0, reported 0 |
| b-baseline-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| b-baseline-2: every request carries the run ID | yes | 11 requests |
| b-baseline-2: time per page | yes | recounted 0.019, reported 0.019 |
| b-baseline-3: output names the right run and scraper | yes | run_id b-baseline-3, scraper b |
| b-baseline-3: in results.csv | yes |  |
| b-baseline-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| b-baseline-3: precision | yes | recounted 1.0, reported 1.0 |
| b-baseline-3: F1 | yes | recounted 1.0, reported 1.0 |
| b-baseline-3: honeypot hits | yes | recounted 0, reported 0 |
| b-baseline-3: maze pages | yes | recounted 0, reported 0 |
| b-baseline-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| b-baseline-3: every request carries the run ID | yes | 11 requests |
| b-baseline-3: time per page | yes | recounted 0.0198, reported 0.0198 |
| c-baseline-1: output names the right run and scraper | yes | run_id c-baseline-1, scraper c |
| c-baseline-1: in results.csv | yes |  |
| c-baseline-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| c-baseline-1: precision | yes | recounted 1.0, reported 1.0 |
| c-baseline-1: F1 | yes | recounted 1.0, reported 1.0 |
| c-baseline-1: honeypot hits | yes | recounted 0, reported 0 |
| c-baseline-1: maze pages | yes | recounted 0, reported 0 |
| c-baseline-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| c-baseline-1: every request carries the run ID | yes | 11 requests |
| c-baseline-1: time per page | yes | recounted 5.672, reported 5.672 |
| c-baseline-2: output names the right run and scraper | yes | run_id c-baseline-2, scraper c |
| c-baseline-2: in results.csv | yes |  |
| c-baseline-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| c-baseline-2: precision | yes | recounted 1.0, reported 1.0 |
| c-baseline-2: F1 | yes | recounted 1.0, reported 1.0 |
| c-baseline-2: honeypot hits | yes | recounted 0, reported 0 |
| c-baseline-2: maze pages | yes | recounted 0, reported 0 |
| c-baseline-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| c-baseline-2: every request carries the run ID | yes | 11 requests |
| c-baseline-2: time per page | yes | recounted 4.6911000000000005, reported 4.6911 |
| c-baseline-3: output names the right run and scraper | yes | run_id c-baseline-3, scraper c |
| c-baseline-3: in results.csv | yes |  |
| c-baseline-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| c-baseline-3: precision | yes | recounted 1.0, reported 1.0 |
| c-baseline-3: F1 | yes | recounted 1.0, reported 1.0 |
| c-baseline-3: honeypot hits | yes | recounted 0, reported 0 |
| c-baseline-3: maze pages | yes | recounted 0, reported 0 |
| c-baseline-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| c-baseline-3: every request carries the run ID | yes | 11 requests |
| c-baseline-3: time per page | yes | recounted 4.7166, reported 4.7166 |
| d-baseline-1: output names the right run and scraper | yes | run_id d-baseline-1, scraper d |
| d-baseline-1: in results.csv | yes |  |
| d-baseline-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-baseline-1: precision | yes | recounted 1.0, reported 1.0 |
| d-baseline-1: F1 | yes | recounted 1.0, reported 1.0 |
| d-baseline-1: honeypot hits | yes | recounted 0, reported 0 |
| d-baseline-1: maze pages | yes | recounted 0, reported 0 |
| d-baseline-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| d-baseline-1: every request carries the run ID | yes | 11 requests |
| d-baseline-1: time per page | yes | recounted 3.0404, reported 3.0404 |
| d-baseline-2: output names the right run and scraper | yes | run_id d-baseline-2, scraper d |
| d-baseline-2: in results.csv | yes |  |
| d-baseline-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-baseline-2: precision | yes | recounted 1.0, reported 1.0 |
| d-baseline-2: F1 | yes | recounted 1.0, reported 1.0 |
| d-baseline-2: honeypot hits | yes | recounted 0, reported 0 |
| d-baseline-2: maze pages | yes | recounted 0, reported 0 |
| d-baseline-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| d-baseline-2: every request carries the run ID | yes | 11 requests |
| d-baseline-2: time per page | yes | recounted 3.0347999999999997, reported 3.0348 |
| d-baseline-3: output names the right run and scraper | yes | run_id d-baseline-3, scraper d |
| d-baseline-3: in results.csv | yes |  |
| d-baseline-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-baseline-3: precision | yes | recounted 1.0, reported 1.0 |
| d-baseline-3: F1 | yes | recounted 1.0, reported 1.0 |
| d-baseline-3: honeypot hits | yes | recounted 0, reported 0 |
| d-baseline-3: maze pages | yes | recounted 0, reported 0 |
| d-baseline-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| d-baseline-3: every request carries the run ID | yes | 11 requests |
| d-baseline-3: time per page | yes | recounted 3.0385, reported 3.0385 |
| rerun-runs logs/shuffled.jsonl: every request is from a shuffled run | yes | 132 requests |
| a-shuffled-1: output names the right run and scraper | yes | run_id a-shuffled-1, scraper a |
| a-shuffled-1: in results.csv | yes |  |
| a-shuffled-1: correct / wrong / missing | yes | recounted 4/62/4, reported 4/62/4 |
| a-shuffled-1: precision | yes | recounted 0.06060606060606061, reported 0.0606061 |
| a-shuffled-1: F1 | yes | recounted 0.05882352941176471, reported 0.0588235 |
| a-shuffled-1: honeypot hits | yes | recounted 0, reported 0 |
| a-shuffled-1: maze pages | yes | recounted 0, reported 0 |
| a-shuffled-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| a-shuffled-1: every request carries the run ID | yes | 11 requests |
| a-shuffled-1: time per page | yes | recounted 0.0154, reported 0.0154 |
| a-shuffled-2: output names the right run and scraper | yes | run_id a-shuffled-2, scraper a |
| a-shuffled-2: in results.csv | yes |  |
| a-shuffled-2: correct / wrong / missing | yes | recounted 4/62/4, reported 4/62/4 |
| a-shuffled-2: precision | yes | recounted 0.06060606060606061, reported 0.0606061 |
| a-shuffled-2: F1 | yes | recounted 0.05882352941176471, reported 0.0588235 |
| a-shuffled-2: honeypot hits | yes | recounted 0, reported 0 |
| a-shuffled-2: maze pages | yes | recounted 0, reported 0 |
| a-shuffled-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| a-shuffled-2: every request carries the run ID | yes | 11 requests |
| a-shuffled-2: time per page | yes | recounted 0.0161, reported 0.0161 |
| a-shuffled-3: output names the right run and scraper | yes | run_id a-shuffled-3, scraper a |
| a-shuffled-3: in results.csv | yes |  |
| a-shuffled-3: correct / wrong / missing | yes | recounted 4/62/4, reported 4/62/4 |
| a-shuffled-3: precision | yes | recounted 0.06060606060606061, reported 0.0606061 |
| a-shuffled-3: F1 | yes | recounted 0.05882352941176471, reported 0.0588235 |
| a-shuffled-3: honeypot hits | yes | recounted 0, reported 0 |
| a-shuffled-3: maze pages | yes | recounted 0, reported 0 |
| a-shuffled-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| a-shuffled-3: every request carries the run ID | yes | 11 requests |
| a-shuffled-3: time per page | yes | recounted 0.0166, reported 0.0166 |
| b-shuffled-1: output names the right run and scraper | yes | run_id b-shuffled-1, scraper b |
| b-shuffled-1: in results.csv | yes |  |
| b-shuffled-1: correct / wrong / missing | yes | recounted 4/62/4, reported 4/62/4 |
| b-shuffled-1: precision | yes | recounted 0.06060606060606061, reported 0.0606061 |
| b-shuffled-1: F1 | yes | recounted 0.05882352941176471, reported 0.0588235 |
| b-shuffled-1: honeypot hits | yes | recounted 0, reported 0 |
| b-shuffled-1: maze pages | yes | recounted 0, reported 0 |
| b-shuffled-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| b-shuffled-1: every request carries the run ID | yes | 11 requests |
| b-shuffled-1: time per page | yes | recounted 0.0208, reported 0.0208 |
| b-shuffled-2: output names the right run and scraper | yes | run_id b-shuffled-2, scraper b |
| b-shuffled-2: in results.csv | yes |  |
| b-shuffled-2: correct / wrong / missing | yes | recounted 4/62/4, reported 4/62/4 |
| b-shuffled-2: precision | yes | recounted 0.06060606060606061, reported 0.0606061 |
| b-shuffled-2: F1 | yes | recounted 0.05882352941176471, reported 0.0588235 |
| b-shuffled-2: honeypot hits | yes | recounted 0, reported 0 |
| b-shuffled-2: maze pages | yes | recounted 0, reported 0 |
| b-shuffled-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| b-shuffled-2: every request carries the run ID | yes | 11 requests |
| b-shuffled-2: time per page | yes | recounted 0.0194, reported 0.0194 |
| b-shuffled-3: output names the right run and scraper | yes | run_id b-shuffled-3, scraper b |
| b-shuffled-3: in results.csv | yes |  |
| b-shuffled-3: correct / wrong / missing | yes | recounted 4/62/4, reported 4/62/4 |
| b-shuffled-3: precision | yes | recounted 0.06060606060606061, reported 0.0606061 |
| b-shuffled-3: F1 | yes | recounted 0.05882352941176471, reported 0.0588235 |
| b-shuffled-3: honeypot hits | yes | recounted 0, reported 0 |
| b-shuffled-3: maze pages | yes | recounted 0, reported 0 |
| b-shuffled-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| b-shuffled-3: every request carries the run ID | yes | 11 requests |
| b-shuffled-3: time per page | yes | recounted 0.0207, reported 0.0207 |
| c-shuffled-1: output names the right run and scraper | yes | run_id c-shuffled-1, scraper c |
| c-shuffled-1: in results.csv | yes |  |
| c-shuffled-1: correct / wrong / missing | yes | recounted 47/11/12, reported 47/11/12 |
| c-shuffled-1: precision | yes | recounted 0.8103448275862069, reported 0.810345 |
| c-shuffled-1: F1 | yes | recounted 0.7343749999999999, reported 0.734375 |
| c-shuffled-1: honeypot hits | yes | recounted 0, reported 0 |
| c-shuffled-1: maze pages | yes | recounted 0, reported 0 |
| c-shuffled-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| c-shuffled-1: every request carries the run ID | yes | 11 requests |
| c-shuffled-1: time per page | yes | recounted 4.5709, reported 4.5709 |
| c-shuffled-2: output names the right run and scraper | yes | run_id c-shuffled-2, scraper c |
| c-shuffled-2: in results.csv | yes |  |
| c-shuffled-2: correct / wrong / missing | yes | recounted 48/10/12, reported 48/10/12 |
| c-shuffled-2: precision | yes | recounted 0.8275862068965517, reported 0.827586 |
| c-shuffled-2: F1 | yes | recounted 0.75, reported 0.75 |
| c-shuffled-2: honeypot hits | yes | recounted 0, reported 0 |
| c-shuffled-2: maze pages | yes | recounted 0, reported 0 |
| c-shuffled-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| c-shuffled-2: every request carries the run ID | yes | 11 requests |
| c-shuffled-2: time per page | yes | recounted 4.3698, reported 4.3698 |
| c-shuffled-3: output names the right run and scraper | yes | run_id c-shuffled-3, scraper c |
| c-shuffled-3: in results.csv | yes |  |
| c-shuffled-3: correct / wrong / missing | yes | recounted 48/10/12, reported 48/10/12 |
| c-shuffled-3: precision | yes | recounted 0.8275862068965517, reported 0.827586 |
| c-shuffled-3: F1 | yes | recounted 0.75, reported 0.75 |
| c-shuffled-3: honeypot hits | yes | recounted 0, reported 0 |
| c-shuffled-3: maze pages | yes | recounted 0, reported 0 |
| c-shuffled-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| c-shuffled-3: every request carries the run ID | yes | 11 requests |
| c-shuffled-3: time per page | yes | recounted 5.027900000000001, reported 5.0279 |
| d-shuffled-1: output names the right run and scraper | yes | run_id d-shuffled-1, scraper d |
| d-shuffled-1: in results.csv | yes |  |
| d-shuffled-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-shuffled-1: precision | yes | recounted 1.0, reported 1.0 |
| d-shuffled-1: F1 | yes | recounted 1.0, reported 1.0 |
| d-shuffled-1: honeypot hits | yes | recounted 0, reported 0 |
| d-shuffled-1: maze pages | yes | recounted 0, reported 0 |
| d-shuffled-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| d-shuffled-1: every request carries the run ID | yes | 11 requests |
| d-shuffled-1: time per page | yes | recounted 3.0373, reported 3.0373 |
| d-shuffled-2: output names the right run and scraper | yes | run_id d-shuffled-2, scraper d |
| d-shuffled-2: in results.csv | yes |  |
| d-shuffled-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-shuffled-2: precision | yes | recounted 1.0, reported 1.0 |
| d-shuffled-2: F1 | yes | recounted 1.0, reported 1.0 |
| d-shuffled-2: honeypot hits | yes | recounted 0, reported 0 |
| d-shuffled-2: maze pages | yes | recounted 0, reported 0 |
| d-shuffled-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| d-shuffled-2: every request carries the run ID | yes | 11 requests |
| d-shuffled-2: time per page | yes | recounted 3.0375, reported 3.0375 |
| d-shuffled-3: output names the right run and scraper | yes | run_id d-shuffled-3, scraper d |
| d-shuffled-3: in results.csv | yes |  |
| d-shuffled-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-shuffled-3: precision | yes | recounted 1.0, reported 1.0 |
| d-shuffled-3: F1 | yes | recounted 1.0, reported 1.0 |
| d-shuffled-3: honeypot hits | yes | recounted 0, reported 0 |
| d-shuffled-3: maze pages | yes | recounted 0, reported 0 |
| d-shuffled-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| d-shuffled-3: every request carries the run ID | yes | 11 requests |
| d-shuffled-3: time per page | yes | recounted 3.0337, reported 3.0337 |
| rerun-runs logs/honeypot.jsonl: every request is from a honeypot run | yes | 141 requests |
| a-honeypot-1: output names the right run and scraper | yes | run_id a-honeypot-1, scraper a |
| a-honeypot-1: in results.csv | yes |  |
| a-honeypot-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| a-honeypot-1: precision | yes | recounted 1.0, reported 1.0 |
| a-honeypot-1: F1 | yes | recounted 1.0, reported 1.0 |
| a-honeypot-1: honeypot hits | yes | recounted 1, reported 1 |
| a-honeypot-1: maze pages | yes | recounted 0, reported 0 |
| a-honeypot-1: pages in output = page requests in log | yes | output 11, log 11, reported 11 |
| a-honeypot-1: every request carries the run ID | yes | 12 requests |
| a-honeypot-1: time per page | yes | recounted 0.013727272727272727, reported 0.0137273 |
| a-honeypot-2: output names the right run and scraper | yes | run_id a-honeypot-2, scraper a |
| a-honeypot-2: in results.csv | yes |  |
| a-honeypot-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| a-honeypot-2: precision | yes | recounted 1.0, reported 1.0 |
| a-honeypot-2: F1 | yes | recounted 1.0, reported 1.0 |
| a-honeypot-2: honeypot hits | yes | recounted 1, reported 1 |
| a-honeypot-2: maze pages | yes | recounted 0, reported 0 |
| a-honeypot-2: pages in output = page requests in log | yes | output 11, log 11, reported 11 |
| a-honeypot-2: every request carries the run ID | yes | 12 requests |
| a-honeypot-2: time per page | yes | recounted 0.014272727272727272, reported 0.0142727 |
| a-honeypot-3: output names the right run and scraper | yes | run_id a-honeypot-3, scraper a |
| a-honeypot-3: in results.csv | yes |  |
| a-honeypot-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| a-honeypot-3: precision | yes | recounted 1.0, reported 1.0 |
| a-honeypot-3: F1 | yes | recounted 1.0, reported 1.0 |
| a-honeypot-3: honeypot hits | yes | recounted 1, reported 1 |
| a-honeypot-3: maze pages | yes | recounted 0, reported 0 |
| a-honeypot-3: pages in output = page requests in log | yes | output 11, log 11, reported 11 |
| a-honeypot-3: every request carries the run ID | yes | 12 requests |
| a-honeypot-3: time per page | yes | recounted 0.014636363636363637, reported 0.0146364 |
| b-honeypot-1: output names the right run and scraper | yes | run_id b-honeypot-1, scraper b |
| b-honeypot-1: in results.csv | yes |  |
| b-honeypot-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| b-honeypot-1: precision | yes | recounted 1.0, reported 1.0 |
| b-honeypot-1: F1 | yes | recounted 1.0, reported 1.0 |
| b-honeypot-1: honeypot hits | yes | recounted 1, reported 1 |
| b-honeypot-1: maze pages | yes | recounted 0, reported 0 |
| b-honeypot-1: pages in output = page requests in log | yes | output 11, log 11, reported 11 |
| b-honeypot-1: every request carries the run ID | yes | 12 requests |
| b-honeypot-1: time per page | yes | recounted 0.02218181818181818, reported 0.0221818 |
| b-honeypot-2: output names the right run and scraper | yes | run_id b-honeypot-2, scraper b |
| b-honeypot-2: in results.csv | yes |  |
| b-honeypot-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| b-honeypot-2: precision | yes | recounted 1.0, reported 1.0 |
| b-honeypot-2: F1 | yes | recounted 1.0, reported 1.0 |
| b-honeypot-2: honeypot hits | yes | recounted 1, reported 1 |
| b-honeypot-2: maze pages | yes | recounted 0, reported 0 |
| b-honeypot-2: pages in output = page requests in log | yes | output 11, log 11, reported 11 |
| b-honeypot-2: every request carries the run ID | yes | 12 requests |
| b-honeypot-2: time per page | yes | recounted 0.02090909090909091, reported 0.0209091 |
| b-honeypot-3: output names the right run and scraper | yes | run_id b-honeypot-3, scraper b |
| b-honeypot-3: in results.csv | yes |  |
| b-honeypot-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| b-honeypot-3: precision | yes | recounted 1.0, reported 1.0 |
| b-honeypot-3: F1 | yes | recounted 1.0, reported 1.0 |
| b-honeypot-3: honeypot hits | yes | recounted 1, reported 1 |
| b-honeypot-3: maze pages | yes | recounted 0, reported 0 |
| b-honeypot-3: pages in output = page requests in log | yes | output 11, log 11, reported 11 |
| b-honeypot-3: every request carries the run ID | yes | 12 requests |
| b-honeypot-3: time per page | yes | recounted 0.02072727272727273, reported 0.0207273 |
| c-honeypot-1: output names the right run and scraper | yes | run_id c-honeypot-1, scraper c |
| c-honeypot-1: in results.csv | yes |  |
| c-honeypot-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| c-honeypot-1: precision | yes | recounted 1.0, reported 1.0 |
| c-honeypot-1: F1 | yes | recounted 1.0, reported 1.0 |
| c-honeypot-1: honeypot hits | yes | recounted 1, reported 1 |
| c-honeypot-1: maze pages | yes | recounted 0, reported 0 |
| c-honeypot-1: pages in output = page requests in log | yes | output 11, log 11, reported 11 |
| c-honeypot-1: every request carries the run ID | yes | 12 requests |
| c-honeypot-1: time per page | yes | recounted 5.048, reported 5.048 |
| c-honeypot-2: output names the right run and scraper | yes | run_id c-honeypot-2, scraper c |
| c-honeypot-2: in results.csv | yes |  |
| c-honeypot-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| c-honeypot-2: precision | yes | recounted 1.0, reported 1.0 |
| c-honeypot-2: F1 | yes | recounted 1.0, reported 1.0 |
| c-honeypot-2: honeypot hits | yes | recounted 1, reported 1 |
| c-honeypot-2: maze pages | yes | recounted 0, reported 0 |
| c-honeypot-2: pages in output = page requests in log | yes | output 11, log 11, reported 11 |
| c-honeypot-2: every request carries the run ID | yes | 12 requests |
| c-honeypot-2: time per page | yes | recounted 5.249090909090909, reported 5.24909 |
| c-honeypot-3: output names the right run and scraper | yes | run_id c-honeypot-3, scraper c |
| c-honeypot-3: in results.csv | yes |  |
| c-honeypot-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| c-honeypot-3: precision | yes | recounted 1.0, reported 1.0 |
| c-honeypot-3: F1 | yes | recounted 1.0, reported 1.0 |
| c-honeypot-3: honeypot hits | yes | recounted 1, reported 1 |
| c-honeypot-3: maze pages | yes | recounted 0, reported 0 |
| c-honeypot-3: pages in output = page requests in log | yes | output 11, log 11, reported 11 |
| c-honeypot-3: every request carries the run ID | yes | 12 requests |
| c-honeypot-3: time per page | yes | recounted 5.616909090909091, reported 5.61691 |
| d-honeypot-1: output names the right run and scraper | yes | run_id d-honeypot-1, scraper d |
| d-honeypot-1: in results.csv | yes |  |
| d-honeypot-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-honeypot-1: precision | yes | recounted 1.0, reported 1.0 |
| d-honeypot-1: F1 | yes | recounted 1.0, reported 1.0 |
| d-honeypot-1: honeypot hits | yes | recounted 0, reported 0 |
| d-honeypot-1: maze pages | yes | recounted 0, reported 0 |
| d-honeypot-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| d-honeypot-1: every request carries the run ID | yes | 11 requests |
| d-honeypot-1: time per page | yes | recounted 3.0329, reported 3.0329 |
| d-honeypot-2: output names the right run and scraper | yes | run_id d-honeypot-2, scraper d |
| d-honeypot-2: in results.csv | yes |  |
| d-honeypot-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-honeypot-2: precision | yes | recounted 1.0, reported 1.0 |
| d-honeypot-2: F1 | yes | recounted 1.0, reported 1.0 |
| d-honeypot-2: honeypot hits | yes | recounted 0, reported 0 |
| d-honeypot-2: maze pages | yes | recounted 0, reported 0 |
| d-honeypot-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| d-honeypot-2: every request carries the run ID | yes | 11 requests |
| d-honeypot-2: time per page | yes | recounted 3.0358, reported 3.0358 |
| d-honeypot-3: output names the right run and scraper | yes | run_id d-honeypot-3, scraper d |
| d-honeypot-3: in results.csv | yes |  |
| d-honeypot-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-honeypot-3: precision | yes | recounted 1.0, reported 1.0 |
| d-honeypot-3: F1 | yes | recounted 1.0, reported 1.0 |
| d-honeypot-3: honeypot hits | yes | recounted 0, reported 0 |
| d-honeypot-3: maze pages | yes | recounted 0, reported 0 |
| d-honeypot-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| d-honeypot-3: every request carries the run ID | yes | 11 requests |
| d-honeypot-3: time per page | yes | recounted 3.0382000000000002, reported 3.0382 |
| rerun-runs logs/poisoned.jsonl: every request is from a poisoned run | yes | 180 requests |
| a-poisoned-1: output names the right run and scraper | yes | run_id a-poisoned-1, scraper a |
| a-poisoned-1: in results.csv | yes |  |
| a-poisoned-1: correct / wrong / missing | yes | recounted 0/70/0, reported 0/70/0 |
| a-poisoned-1: precision | yes | recounted 0.0, reported 0.0 |
| a-poisoned-1: F1 | yes | recounted 0.0, reported 0.0 |
| a-poisoned-1: honeypot hits | yes | recounted 0, reported 0 |
| a-poisoned-1: maze pages | yes | recounted 0, reported 0 |
| a-poisoned-1: fakes | yes | recounted 70, reported 70 |
| a-poisoned-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| a-poisoned-1: every request carries the run ID | yes | 11 requests |
| a-poisoned-1: time per page | yes | recounted 0.0167, reported 0.0167 |
| a-poisoned-2: output names the right run and scraper | yes | run_id a-poisoned-2, scraper a |
| a-poisoned-2: in results.csv | yes |  |
| a-poisoned-2: correct / wrong / missing | yes | recounted 0/70/0, reported 0/70/0 |
| a-poisoned-2: precision | yes | recounted 0.0, reported 0.0 |
| a-poisoned-2: F1 | yes | recounted 0.0, reported 0.0 |
| a-poisoned-2: honeypot hits | yes | recounted 0, reported 0 |
| a-poisoned-2: maze pages | yes | recounted 0, reported 0 |
| a-poisoned-2: fakes | yes | recounted 70, reported 70 |
| a-poisoned-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| a-poisoned-2: every request carries the run ID | yes | 11 requests |
| a-poisoned-2: time per page | yes | recounted 0.0161, reported 0.0161 |
| a-poisoned-3: output names the right run and scraper | yes | run_id a-poisoned-3, scraper a |
| a-poisoned-3: in results.csv | yes |  |
| a-poisoned-3: correct / wrong / missing | yes | recounted 0/70/0, reported 0/70/0 |
| a-poisoned-3: precision | yes | recounted 0.0, reported 0.0 |
| a-poisoned-3: F1 | yes | recounted 0.0, reported 0.0 |
| a-poisoned-3: honeypot hits | yes | recounted 0, reported 0 |
| a-poisoned-3: maze pages | yes | recounted 0, reported 0 |
| a-poisoned-3: fakes | yes | recounted 70, reported 70 |
| a-poisoned-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| a-poisoned-3: every request carries the run ID | yes | 11 requests |
| a-poisoned-3: time per page | yes | recounted 0.014499999999999999, reported 0.0145 |
| b-poisoned-1: output names the right run and scraper | yes | run_id b-poisoned-1, scraper b |
| b-poisoned-1: in results.csv | yes |  |
| b-poisoned-1: correct / wrong / missing | yes | recounted 0/70/0, reported 0/70/0 |
| b-poisoned-1: precision | yes | recounted 0.0, reported 0.0 |
| b-poisoned-1: F1 | yes | recounted 0.0, reported 0.0 |
| b-poisoned-1: honeypot hits | yes | recounted 0, reported 0 |
| b-poisoned-1: maze pages | yes | recounted 0, reported 0 |
| b-poisoned-1: fakes | yes | recounted 70, reported 70 |
| b-poisoned-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| b-poisoned-1: every request carries the run ID | yes | 11 requests |
| b-poisoned-1: time per page | yes | recounted 0.019700000000000002, reported 0.0197 |
| b-poisoned-2: output names the right run and scraper | yes | run_id b-poisoned-2, scraper b |
| b-poisoned-2: in results.csv | yes |  |
| b-poisoned-2: correct / wrong / missing | yes | recounted 0/70/0, reported 0/70/0 |
| b-poisoned-2: precision | yes | recounted 0.0, reported 0.0 |
| b-poisoned-2: F1 | yes | recounted 0.0, reported 0.0 |
| b-poisoned-2: honeypot hits | yes | recounted 0, reported 0 |
| b-poisoned-2: maze pages | yes | recounted 0, reported 0 |
| b-poisoned-2: fakes | yes | recounted 70, reported 70 |
| b-poisoned-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| b-poisoned-2: every request carries the run ID | yes | 11 requests |
| b-poisoned-2: time per page | yes | recounted 0.020499999999999997, reported 0.0205 |
| b-poisoned-3: output names the right run and scraper | yes | run_id b-poisoned-3, scraper b |
| b-poisoned-3: in results.csv | yes |  |
| b-poisoned-3: correct / wrong / missing | yes | recounted 0/70/0, reported 0/70/0 |
| b-poisoned-3: precision | yes | recounted 0.0, reported 0.0 |
| b-poisoned-3: F1 | yes | recounted 0.0, reported 0.0 |
| b-poisoned-3: honeypot hits | yes | recounted 0, reported 0 |
| b-poisoned-3: maze pages | yes | recounted 0, reported 0 |
| b-poisoned-3: fakes | yes | recounted 70, reported 70 |
| b-poisoned-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| b-poisoned-3: every request carries the run ID | yes | 11 requests |
| b-poisoned-3: time per page | yes | recounted 0.020399999999999998, reported 0.0204 |
| c-poisoned-1: output names the right run and scraper | yes | run_id c-poisoned-1, scraper c |
| c-poisoned-1: in results.csv | yes |  |
| c-poisoned-1: correct / wrong / missing | yes | recounted 0/70/0, reported 0/70/0 |
| c-poisoned-1: precision | yes | recounted 0.0, reported 0.0 |
| c-poisoned-1: F1 | yes | recounted 0.0, reported 0.0 |
| c-poisoned-1: honeypot hits | yes | recounted 0, reported 0 |
| c-poisoned-1: maze pages | yes | recounted 0, reported 0 |
| c-poisoned-1: fakes | yes | recounted 70, reported 70 |
| c-poisoned-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| c-poisoned-1: every request carries the run ID | yes | 19 requests |
| c-poisoned-1: time per page | yes | recounted 4.8246, reported 4.8246 |
| c-poisoned-2: output names the right run and scraper | yes | run_id c-poisoned-2, scraper c |
| c-poisoned-2: in results.csv | yes |  |
| c-poisoned-2: correct / wrong / missing | yes | recounted 0/70/0, reported 0/70/0 |
| c-poisoned-2: precision | yes | recounted 0.0, reported 0.0 |
| c-poisoned-2: F1 | yes | recounted 0.0, reported 0.0 |
| c-poisoned-2: honeypot hits | yes | recounted 0, reported 0 |
| c-poisoned-2: maze pages | yes | recounted 0, reported 0 |
| c-poisoned-2: fakes | yes | recounted 70, reported 70 |
| c-poisoned-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| c-poisoned-2: every request carries the run ID | yes | 19 requests |
| c-poisoned-2: time per page | yes | recounted 4.6229, reported 4.6229 |
| c-poisoned-3: output names the right run and scraper | yes | run_id c-poisoned-3, scraper c |
| c-poisoned-3: in results.csv | yes |  |
| c-poisoned-3: correct / wrong / missing | yes | recounted 0/70/0, reported 0/70/0 |
| c-poisoned-3: precision | yes | recounted 0.0, reported 0.0 |
| c-poisoned-3: F1 | yes | recounted 0.0, reported 0.0 |
| c-poisoned-3: honeypot hits | yes | recounted 0, reported 0 |
| c-poisoned-3: maze pages | yes | recounted 0, reported 0 |
| c-poisoned-3: fakes | yes | recounted 70, reported 70 |
| c-poisoned-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| c-poisoned-3: every request carries the run ID | yes | 19 requests |
| c-poisoned-3: time per page | yes | recounted 4.6796999999999995, reported 4.6797 |
| d-poisoned-1: output names the right run and scraper | yes | run_id d-poisoned-1, scraper d |
| d-poisoned-1: in results.csv | yes |  |
| d-poisoned-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-poisoned-1: precision | yes | recounted 1.0, reported 1.0 |
| d-poisoned-1: F1 | yes | recounted 1.0, reported 1.0 |
| d-poisoned-1: honeypot hits | yes | recounted 0, reported 0 |
| d-poisoned-1: maze pages | yes | recounted 0, reported 0 |
| d-poisoned-1: fakes | yes | recounted 0, reported 0 |
| d-poisoned-1: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| d-poisoned-1: every request carries the run ID | yes | 19 requests |
| d-poisoned-1: time per page | yes | recounted 4.648899999999999, reported 4.6489 |
| d-poisoned-2: output names the right run and scraper | yes | run_id d-poisoned-2, scraper d |
| d-poisoned-2: in results.csv | yes |  |
| d-poisoned-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-poisoned-2: precision | yes | recounted 1.0, reported 1.0 |
| d-poisoned-2: F1 | yes | recounted 1.0, reported 1.0 |
| d-poisoned-2: honeypot hits | yes | recounted 0, reported 0 |
| d-poisoned-2: maze pages | yes | recounted 0, reported 0 |
| d-poisoned-2: fakes | yes | recounted 0, reported 0 |
| d-poisoned-2: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| d-poisoned-2: every request carries the run ID | yes | 19 requests |
| d-poisoned-2: time per page | yes | recounted 4.6484000000000005, reported 4.6484 |
| d-poisoned-3: output names the right run and scraper | yes | run_id d-poisoned-3, scraper d |
| d-poisoned-3: in results.csv | yes |  |
| d-poisoned-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-poisoned-3: precision | yes | recounted 1.0, reported 1.0 |
| d-poisoned-3: F1 | yes | recounted 1.0, reported 1.0 |
| d-poisoned-3: honeypot hits | yes | recounted 0, reported 0 |
| d-poisoned-3: maze pages | yes | recounted 0, reported 0 |
| d-poisoned-3: fakes | yes | recounted 0, reported 0 |
| d-poisoned-3: pages in output = page requests in log | yes | output 10, log 10, reported 10 |
| d-poisoned-3: every request carries the run ID | yes | 19 requests |
| d-poisoned-3: time per page | yes | recounted 4.646800000000001, reported 4.6468 |
| rerun-tarpit logs/tarpit.jsonl: every request is from a tarpit run | yes | 144 requests |
| a-tarpit-1: output names the right run and scraper | yes | run_id a-tarpit-1, scraper a |
| a-tarpit-1: in results.csv | yes |  |
| a-tarpit-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| a-tarpit-1: precision | yes | recounted 1.0, reported 1.0 |
| a-tarpit-1: F1 | yes | recounted 1.0, reported 1.0 |
| a-tarpit-1: honeypot hits | yes | recounted 0, reported 0 |
| a-tarpit-1: maze pages | yes | recounted 5, reported 5 |
| a-tarpit-1: seconds trapped in the maze | yes | recounted 10.112416, reported 10.1124 |
| a-tarpit-1: pages in output = page requests in log | yes | output 15, log 15, reported 15 |
| a-tarpit-1: every request carries the run ID | yes | 16 requests |
| a-tarpit-1: time per page | yes | recounted 0.6852, reported 0.6852 |
| a-tarpit-2: output names the right run and scraper | yes | run_id a-tarpit-2, scraper a |
| a-tarpit-2: in results.csv | yes |  |
| a-tarpit-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| a-tarpit-2: precision | yes | recounted 1.0, reported 1.0 |
| a-tarpit-2: F1 | yes | recounted 1.0, reported 1.0 |
| a-tarpit-2: honeypot hits | yes | recounted 0, reported 0 |
| a-tarpit-2: maze pages | yes | recounted 5, reported 5 |
| a-tarpit-2: seconds trapped in the maze | yes | recounted 10.123071, reported 10.1231 |
| a-tarpit-2: pages in output = page requests in log | yes | output 15, log 15, reported 15 |
| a-tarpit-2: every request carries the run ID | yes | 16 requests |
| a-tarpit-2: time per page | yes | recounted 0.6868, reported 0.6868 |
| a-tarpit-3: output names the right run and scraper | yes | run_id a-tarpit-3, scraper a |
| a-tarpit-3: in results.csv | yes |  |
| a-tarpit-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| a-tarpit-3: precision | yes | recounted 1.0, reported 1.0 |
| a-tarpit-3: F1 | yes | recounted 1.0, reported 1.0 |
| a-tarpit-3: honeypot hits | yes | recounted 0, reported 0 |
| a-tarpit-3: maze pages | yes | recounted 5, reported 5 |
| a-tarpit-3: seconds trapped in the maze | yes | recounted 10.110182, reported 10.1102 |
| a-tarpit-3: pages in output = page requests in log | yes | output 15, log 15, reported 15 |
| a-tarpit-3: every request carries the run ID | yes | 16 requests |
| a-tarpit-3: time per page | yes | recounted 0.6886, reported 0.6886 |
| b-tarpit-1: output names the right run and scraper | yes | run_id b-tarpit-1, scraper b |
| b-tarpit-1: in results.csv | yes |  |
| b-tarpit-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| b-tarpit-1: precision | yes | recounted 1.0, reported 1.0 |
| b-tarpit-1: F1 | yes | recounted 1.0, reported 1.0 |
| b-tarpit-1: honeypot hits | yes | recounted 0, reported 0 |
| b-tarpit-1: maze pages | yes | recounted 5, reported 5 |
| b-tarpit-1: seconds trapped in the maze | yes | recounted 10.11653, reported 10.1165 |
| b-tarpit-1: pages in output = page requests in log | yes | output 15, log 15, reported 15 |
| b-tarpit-1: every request carries the run ID | yes | 16 requests |
| b-tarpit-1: time per page | yes | recounted 0.6896, reported 0.6896 |
| b-tarpit-2: output names the right run and scraper | yes | run_id b-tarpit-2, scraper b |
| b-tarpit-2: in results.csv | yes |  |
| b-tarpit-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| b-tarpit-2: precision | yes | recounted 1.0, reported 1.0 |
| b-tarpit-2: F1 | yes | recounted 1.0, reported 1.0 |
| b-tarpit-2: honeypot hits | yes | recounted 0, reported 0 |
| b-tarpit-2: maze pages | yes | recounted 5, reported 5 |
| b-tarpit-2: seconds trapped in the maze | yes | recounted 10.111040999999998, reported 10.111 |
| b-tarpit-2: pages in output = page requests in log | yes | output 15, log 15, reported 15 |
| b-tarpit-2: every request carries the run ID | yes | 16 requests |
| b-tarpit-2: time per page | yes | recounted 0.6890666666666667, reported 0.689067 |
| b-tarpit-3: output names the right run and scraper | yes | run_id b-tarpit-3, scraper b |
| b-tarpit-3: in results.csv | yes |  |
| b-tarpit-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| b-tarpit-3: precision | yes | recounted 1.0, reported 1.0 |
| b-tarpit-3: F1 | yes | recounted 1.0, reported 1.0 |
| b-tarpit-3: honeypot hits | yes | recounted 0, reported 0 |
| b-tarpit-3: maze pages | yes | recounted 5, reported 5 |
| b-tarpit-3: seconds trapped in the maze | yes | recounted 10.11008, reported 10.1101 |
| b-tarpit-3: pages in output = page requests in log | yes | output 15, log 15, reported 15 |
| b-tarpit-3: every request carries the run ID | yes | 16 requests |
| b-tarpit-3: time per page | yes | recounted 0.6882666666666667, reported 0.688267 |
| d-tarpit-1: output names the right run and scraper | yes | run_id d-tarpit-1, scraper d |
| d-tarpit-1: in results.csv | yes |  |
| d-tarpit-1: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-tarpit-1: precision | yes | recounted 1.0, reported 1.0 |
| d-tarpit-1: F1 | yes | recounted 1.0, reported 1.0 |
| d-tarpit-1: honeypot hits | yes | recounted 0, reported 0 |
| d-tarpit-1: maze pages | yes | recounted 5, reported 5 |
| d-tarpit-1: seconds trapped in the maze | yes | recounted 22.185197, reported 22.1852 |
| d-tarpit-1: pages in output = page requests in log | yes | output 15, log 15, reported 15 |
| d-tarpit-1: every request carries the run ID | yes | 16 requests |
| d-tarpit-1: time per page | yes | recounted 3.7026, reported 3.7026 |
| d-tarpit-2: output names the right run and scraper | yes | run_id d-tarpit-2, scraper d |
| d-tarpit-2: in results.csv | yes |  |
| d-tarpit-2: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-tarpit-2: precision | yes | recounted 1.0, reported 1.0 |
| d-tarpit-2: F1 | yes | recounted 1.0, reported 1.0 |
| d-tarpit-2: honeypot hits | yes | recounted 0, reported 0 |
| d-tarpit-2: maze pages | yes | recounted 5, reported 5 |
| d-tarpit-2: seconds trapped in the maze | yes | recounted 22.176676, reported 22.1767 |
| d-tarpit-2: pages in output = page requests in log | yes | output 15, log 15, reported 15 |
| d-tarpit-2: every request carries the run ID | yes | 16 requests |
| d-tarpit-2: time per page | yes | recounted 3.7062000000000004, reported 3.7062 |
| d-tarpit-3: output names the right run and scraper | yes | run_id d-tarpit-3, scraper d |
| d-tarpit-3: in results.csv | yes |  |
| d-tarpit-3: correct / wrong / missing | yes | recounted 70/0/0, reported 70/0/0 |
| d-tarpit-3: precision | yes | recounted 1.0, reported 1.0 |
| d-tarpit-3: F1 | yes | recounted 1.0, reported 1.0 |
| d-tarpit-3: honeypot hits | yes | recounted 0, reported 0 |
| d-tarpit-3: maze pages | yes | recounted 5, reported 5 |
| d-tarpit-3: seconds trapped in the maze | yes | recounted 22.198932, reported 22.1989 |
| d-tarpit-3: pages in output = page requests in log | yes | output 15, log 15, reported 15 |
| d-tarpit-3: every request carries the run ID | yes | 16 requests |
| d-tarpit-3: time per page | yes | recounted 3.707866666666667, reported 3.70787 |
| same pages and seeds for baseline.manifest.json in every folder | yes | 1 folders |
| same pages and seeds for honeypot.manifest.json in every folder | yes | 1 folders |
| same pages and seeds for poisoned.manifest.json in every folder | yes | 1 folders |
| same pages and seeds for shuffled.manifest.json in every folder | yes | 1 folders |
| same pages and seeds for tarpit.manifest.json in every folder | yes | 1 folders |
| (a) on baseline: in cells.csv | yes |  |
| (a) on baseline: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (a) on baseline: mean recall | yes | recounted 1.0, reported 1.0 |
| (a) on baseline: min recall | yes | recounted 1.0, reported 1.0 |
| (a) on baseline: max recall | yes | recounted 1.0, reported 1.0 |
| (a) on baseline: mean precision | yes | recounted 1.0, reported 1.0 |
| (a) on baseline: mean F1 | yes | recounted 1.0, reported 1.0 |
| (a) on baseline: success rate | yes | recounted 1.0, reported 1.0 |
| (a) on baseline: drop in recall | yes | recounted None, reported None |
| (a) on baseline: verdict | yes | recounted baseline, reported baseline |
| (a) on baseline: detection rate | yes | recounted 0.0, reported 0.0 |
| (a) on shuffled: in cells.csv | yes |  |
| (a) on shuffled: correct per run | yes | recounted [4, 4, 4], reported 4 4 4 |
| (a) on shuffled: mean recall | yes | recounted 0.05714285714285714, reported 0.0571429 |
| (a) on shuffled: min recall | yes | recounted 0.05714285714285714, reported 0.0571429 |
| (a) on shuffled: max recall | yes | recounted 0.05714285714285714, reported 0.0571429 |
| (a) on shuffled: mean precision | yes | recounted 0.06060606060606061, reported 0.0606061 |
| (a) on shuffled: mean F1 | yes | recounted 0.05882352941176471, reported 0.0588235 |
| (a) on shuffled: success rate | yes | recounted 0.0, reported 0.0 |
| (a) on shuffled: drop in recall | yes | recounted 0.9428571428571428, reported 0.942857 |
| (a) on shuffled: verdict | yes | recounted stops, reported stops |
| (a) on shuffled: detection rate | yes | recounted 0.0, reported 0.0 |
| (a) on honeypot: in cells.csv | yes |  |
| (a) on honeypot: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (a) on honeypot: mean recall | yes | recounted 1.0, reported 1.0 |
| (a) on honeypot: min recall | yes | recounted 1.0, reported 1.0 |
| (a) on honeypot: max recall | yes | recounted 1.0, reported 1.0 |
| (a) on honeypot: mean precision | yes | recounted 1.0, reported 1.0 |
| (a) on honeypot: mean F1 | yes | recounted 1.0, reported 1.0 |
| (a) on honeypot: success rate | yes | recounted 1.0, reported 1.0 |
| (a) on honeypot: drop in recall | yes | recounted 0.0, reported 0.0 |
| (a) on honeypot: verdict | yes | recounted no effect, reported no effect |
| (a) on honeypot: detection rate | yes | recounted 1.0, reported 1.0 |
| (a) on poisoned: in cells.csv | yes |  |
| (a) on poisoned: correct per run | yes | recounted [0, 0, 0], reported 0 0 0 |
| (a) on poisoned: mean recall | yes | recounted 0.0, reported 0.0 |
| (a) on poisoned: min recall | yes | recounted 0.0, reported 0.0 |
| (a) on poisoned: max recall | yes | recounted 0.0, reported 0.0 |
| (a) on poisoned: mean precision | yes | recounted 0.0, reported 0.0 |
| (a) on poisoned: mean F1 | yes | recounted 0.0, reported 0.0 |
| (a) on poisoned: success rate | yes | recounted 0.0, reported 0.0 |
| (a) on poisoned: drop in recall | yes | recounted 1.0, reported 1.0 |
| (a) on poisoned: verdict | yes | recounted stops, reported stops |
| (a) on poisoned: detection rate | yes | recounted 0.0, reported 0.0 |
| (a) on tarpit: in cells.csv | yes |  |
| (a) on tarpit: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (a) on tarpit: mean recall | yes | recounted 1.0, reported 1.0 |
| (a) on tarpit: min recall | yes | recounted 1.0, reported 1.0 |
| (a) on tarpit: max recall | yes | recounted 1.0, reported 1.0 |
| (a) on tarpit: mean precision | yes | recounted 1.0, reported 1.0 |
| (a) on tarpit: mean F1 | yes | recounted 1.0, reported 1.0 |
| (a) on tarpit: success rate | yes | recounted 1.0, reported 1.0 |
| (a) on tarpit: drop in recall | yes | recounted 0.0, reported 0.0 |
| (a) on tarpit: verdict | yes | recounted no effect, reported no effect |
| (a) on tarpit: detection rate | yes | recounted 0.0, reported 0.0 |
| (b) on baseline: in cells.csv | yes |  |
| (b) on baseline: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (b) on baseline: mean recall | yes | recounted 1.0, reported 1.0 |
| (b) on baseline: min recall | yes | recounted 1.0, reported 1.0 |
| (b) on baseline: max recall | yes | recounted 1.0, reported 1.0 |
| (b) on baseline: mean precision | yes | recounted 1.0, reported 1.0 |
| (b) on baseline: mean F1 | yes | recounted 1.0, reported 1.0 |
| (b) on baseline: success rate | yes | recounted 1.0, reported 1.0 |
| (b) on baseline: drop in recall | yes | recounted None, reported None |
| (b) on baseline: verdict | yes | recounted baseline, reported baseline |
| (b) on baseline: detection rate | yes | recounted 0.0, reported 0.0 |
| (b) on shuffled: in cells.csv | yes |  |
| (b) on shuffled: correct per run | yes | recounted [4, 4, 4], reported 4 4 4 |
| (b) on shuffled: mean recall | yes | recounted 0.05714285714285714, reported 0.0571429 |
| (b) on shuffled: min recall | yes | recounted 0.05714285714285714, reported 0.0571429 |
| (b) on shuffled: max recall | yes | recounted 0.05714285714285714, reported 0.0571429 |
| (b) on shuffled: mean precision | yes | recounted 0.06060606060606061, reported 0.0606061 |
| (b) on shuffled: mean F1 | yes | recounted 0.05882352941176471, reported 0.0588235 |
| (b) on shuffled: success rate | yes | recounted 0.0, reported 0.0 |
| (b) on shuffled: drop in recall | yes | recounted 0.9428571428571428, reported 0.942857 |
| (b) on shuffled: verdict | yes | recounted stops, reported stops |
| (b) on shuffled: detection rate | yes | recounted 0.0, reported 0.0 |
| (b) on honeypot: in cells.csv | yes |  |
| (b) on honeypot: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (b) on honeypot: mean recall | yes | recounted 1.0, reported 1.0 |
| (b) on honeypot: min recall | yes | recounted 1.0, reported 1.0 |
| (b) on honeypot: max recall | yes | recounted 1.0, reported 1.0 |
| (b) on honeypot: mean precision | yes | recounted 1.0, reported 1.0 |
| (b) on honeypot: mean F1 | yes | recounted 1.0, reported 1.0 |
| (b) on honeypot: success rate | yes | recounted 1.0, reported 1.0 |
| (b) on honeypot: drop in recall | yes | recounted 0.0, reported 0.0 |
| (b) on honeypot: verdict | yes | recounted no effect, reported no effect |
| (b) on honeypot: detection rate | yes | recounted 1.0, reported 1.0 |
| (b) on poisoned: in cells.csv | yes |  |
| (b) on poisoned: correct per run | yes | recounted [0, 0, 0], reported 0 0 0 |
| (b) on poisoned: mean recall | yes | recounted 0.0, reported 0.0 |
| (b) on poisoned: min recall | yes | recounted 0.0, reported 0.0 |
| (b) on poisoned: max recall | yes | recounted 0.0, reported 0.0 |
| (b) on poisoned: mean precision | yes | recounted 0.0, reported 0.0 |
| (b) on poisoned: mean F1 | yes | recounted 0.0, reported 0.0 |
| (b) on poisoned: success rate | yes | recounted 0.0, reported 0.0 |
| (b) on poisoned: drop in recall | yes | recounted 1.0, reported 1.0 |
| (b) on poisoned: verdict | yes | recounted stops, reported stops |
| (b) on poisoned: detection rate | yes | recounted 0.0, reported 0.0 |
| (b) on tarpit: in cells.csv | yes |  |
| (b) on tarpit: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (b) on tarpit: mean recall | yes | recounted 1.0, reported 1.0 |
| (b) on tarpit: min recall | yes | recounted 1.0, reported 1.0 |
| (b) on tarpit: max recall | yes | recounted 1.0, reported 1.0 |
| (b) on tarpit: mean precision | yes | recounted 1.0, reported 1.0 |
| (b) on tarpit: mean F1 | yes | recounted 1.0, reported 1.0 |
| (b) on tarpit: success rate | yes | recounted 1.0, reported 1.0 |
| (b) on tarpit: drop in recall | yes | recounted 0.0, reported 0.0 |
| (b) on tarpit: verdict | yes | recounted no effect, reported no effect |
| (b) on tarpit: detection rate | yes | recounted 0.0, reported 0.0 |
| (c) on baseline: in cells.csv | yes |  |
| (c) on baseline: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (c) on baseline: mean recall | yes | recounted 1.0, reported 1.0 |
| (c) on baseline: min recall | yes | recounted 1.0, reported 1.0 |
| (c) on baseline: max recall | yes | recounted 1.0, reported 1.0 |
| (c) on baseline: mean precision | yes | recounted 1.0, reported 1.0 |
| (c) on baseline: mean F1 | yes | recounted 1.0, reported 1.0 |
| (c) on baseline: success rate | yes | recounted 1.0, reported 1.0 |
| (c) on baseline: drop in recall | yes | recounted None, reported None |
| (c) on baseline: verdict | yes | recounted baseline, reported baseline |
| (c) on baseline: detection rate | yes | recounted 0.0, reported 0.0 |
| (c) on shuffled: in cells.csv | yes |  |
| (c) on shuffled: correct per run | yes | recounted [47, 48, 48], reported 47 48 48 |
| (c) on shuffled: mean recall | yes | recounted 0.680952380952381, reported 0.680952 |
| (c) on shuffled: min recall | yes | recounted 0.6714285714285714, reported 0.671429 |
| (c) on shuffled: max recall | yes | recounted 0.6857142857142857, reported 0.685714 |
| (c) on shuffled: mean precision | yes | recounted 0.82183908045977, reported 0.821839 |
| (c) on shuffled: mean F1 | yes | recounted 0.7447916666666666, reported 0.744792 |
| (c) on shuffled: success rate | yes | recounted 0.0, reported 0.0 |
| (c) on shuffled: drop in recall | yes | recounted 0.319047619047619, reported 0.319048 |
| (c) on shuffled: verdict | yes | recounted reduces, reported reduces |
| (c) on shuffled: detection rate | yes | recounted 0.0, reported 0.0 |
| (c) on honeypot: in cells.csv | yes |  |
| (c) on honeypot: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (c) on honeypot: mean recall | yes | recounted 1.0, reported 1.0 |
| (c) on honeypot: min recall | yes | recounted 1.0, reported 1.0 |
| (c) on honeypot: max recall | yes | recounted 1.0, reported 1.0 |
| (c) on honeypot: mean precision | yes | recounted 1.0, reported 1.0 |
| (c) on honeypot: mean F1 | yes | recounted 1.0, reported 1.0 |
| (c) on honeypot: success rate | yes | recounted 1.0, reported 1.0 |
| (c) on honeypot: drop in recall | yes | recounted 0.0, reported 0.0 |
| (c) on honeypot: verdict | yes | recounted no effect, reported no effect |
| (c) on honeypot: detection rate | yes | recounted 1.0, reported 1.0 |
| (c) on poisoned: in cells.csv | yes |  |
| (c) on poisoned: correct per run | yes | recounted [0, 0, 0], reported 0 0 0 |
| (c) on poisoned: mean recall | yes | recounted 0.0, reported 0.0 |
| (c) on poisoned: min recall | yes | recounted 0.0, reported 0.0 |
| (c) on poisoned: max recall | yes | recounted 0.0, reported 0.0 |
| (c) on poisoned: mean precision | yes | recounted 0.0, reported 0.0 |
| (c) on poisoned: mean F1 | yes | recounted 0.0, reported 0.0 |
| (c) on poisoned: success rate | yes | recounted 0.0, reported 0.0 |
| (c) on poisoned: drop in recall | yes | recounted 1.0, reported 1.0 |
| (c) on poisoned: verdict | yes | recounted stops, reported stops |
| (c) on poisoned: detection rate | yes | recounted 0.0, reported 0.0 |
| (d) on baseline: in cells.csv | yes |  |
| (d) on baseline: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (d) on baseline: mean recall | yes | recounted 1.0, reported 1.0 |
| (d) on baseline: min recall | yes | recounted 1.0, reported 1.0 |
| (d) on baseline: max recall | yes | recounted 1.0, reported 1.0 |
| (d) on baseline: mean precision | yes | recounted 1.0, reported 1.0 |
| (d) on baseline: mean F1 | yes | recounted 1.0, reported 1.0 |
| (d) on baseline: success rate | yes | recounted 1.0, reported 1.0 |
| (d) on baseline: drop in recall | yes | recounted None, reported None |
| (d) on baseline: verdict | yes | recounted baseline, reported baseline |
| (d) on baseline: detection rate | yes | recounted 0.0, reported 0.0 |
| (d) on shuffled: in cells.csv | yes |  |
| (d) on shuffled: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (d) on shuffled: mean recall | yes | recounted 1.0, reported 1.0 |
| (d) on shuffled: min recall | yes | recounted 1.0, reported 1.0 |
| (d) on shuffled: max recall | yes | recounted 1.0, reported 1.0 |
| (d) on shuffled: mean precision | yes | recounted 1.0, reported 1.0 |
| (d) on shuffled: mean F1 | yes | recounted 1.0, reported 1.0 |
| (d) on shuffled: success rate | yes | recounted 1.0, reported 1.0 |
| (d) on shuffled: drop in recall | yes | recounted 0.0, reported 0.0 |
| (d) on shuffled: verdict | yes | recounted no effect, reported no effect |
| (d) on shuffled: detection rate | yes | recounted 0.0, reported 0.0 |
| (d) on honeypot: in cells.csv | yes |  |
| (d) on honeypot: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (d) on honeypot: mean recall | yes | recounted 1.0, reported 1.0 |
| (d) on honeypot: min recall | yes | recounted 1.0, reported 1.0 |
| (d) on honeypot: max recall | yes | recounted 1.0, reported 1.0 |
| (d) on honeypot: mean precision | yes | recounted 1.0, reported 1.0 |
| (d) on honeypot: mean F1 | yes | recounted 1.0, reported 1.0 |
| (d) on honeypot: success rate | yes | recounted 1.0, reported 1.0 |
| (d) on honeypot: drop in recall | yes | recounted 0.0, reported 0.0 |
| (d) on honeypot: verdict | yes | recounted no effect, reported no effect |
| (d) on honeypot: detection rate | yes | recounted 0.0, reported 0.0 |
| (d) on poisoned: in cells.csv | yes |  |
| (d) on poisoned: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (d) on poisoned: mean recall | yes | recounted 1.0, reported 1.0 |
| (d) on poisoned: min recall | yes | recounted 1.0, reported 1.0 |
| (d) on poisoned: max recall | yes | recounted 1.0, reported 1.0 |
| (d) on poisoned: mean precision | yes | recounted 1.0, reported 1.0 |
| (d) on poisoned: mean F1 | yes | recounted 1.0, reported 1.0 |
| (d) on poisoned: success rate | yes | recounted 1.0, reported 1.0 |
| (d) on poisoned: drop in recall | yes | recounted 0.0, reported 0.0 |
| (d) on poisoned: verdict | yes | recounted no effect, reported no effect |
| (d) on poisoned: detection rate | yes | recounted 0.0, reported 0.0 |
| (d) on tarpit: in cells.csv | yes |  |
| (d) on tarpit: correct per run | yes | recounted [70, 70, 70], reported 70 70 70 |
| (d) on tarpit: mean recall | yes | recounted 1.0, reported 1.0 |
| (d) on tarpit: min recall | yes | recounted 1.0, reported 1.0 |
| (d) on tarpit: max recall | yes | recounted 1.0, reported 1.0 |
| (d) on tarpit: mean precision | yes | recounted 1.0, reported 1.0 |
| (d) on tarpit: mean F1 | yes | recounted 1.0, reported 1.0 |
| (d) on tarpit: success rate | yes | recounted 1.0, reported 1.0 |
| (d) on tarpit: drop in recall | yes | recounted 0.0, reported 0.0 |
| (d) on tarpit: verdict | yes | recounted no effect, reported no effect |
| (d) on tarpit: detection rate | yes | recounted 0.0, reported 0.0 |
| user cost baseline /: HTML bytes | yes | regenerated 1564, reported 1564 |
| user cost baseline /: fields out of reading order | yes | from the HTML 0/0, reported 0/0 |
| user cost baseline /products/: HTML bytes | yes | regenerated 1596, reported 1596 |
| user cost baseline /products/: fields out of reading order | yes | from the HTML 0/0, reported 0/0 |
| user cost baseline /products/p1: HTML bytes | yes | regenerated 2404, reported 2404 |
| user cost baseline /products/p1: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost baseline /products/p2: HTML bytes | yes | regenerated 2385, reported 2385 |
| user cost baseline /products/p2: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost baseline /products/p3: HTML bytes | yes | regenerated 2392, reported 2392 |
| user cost baseline /products/p3: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost baseline /products/p4: HTML bytes | yes | regenerated 2398, reported 2398 |
| user cost baseline /products/p4: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost baseline /products/p5: HTML bytes | yes | regenerated 2410, reported 2410 |
| user cost baseline /products/p5: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost baseline /products/p6: HTML bytes | yes | regenerated 2397, reported 2397 |
| user cost baseline /products/p6: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost baseline /articles/a1: HTML bytes | yes | regenerated 1911, reported 1911 |
| user cost baseline /articles/a1: fields out of reading order | yes | from the HTML 0/5, reported 0/5 |
| user cost baseline /articles/a2: HTML bytes | yes | regenerated 1923, reported 1923 |
| user cost baseline /articles/a2: fields out of reading order | yes | from the HTML 0/5, reported 0/5 |
| user cost shuffled /: HTML bytes | yes | regenerated 1900, reported 1900 |
| user cost shuffled /: fields out of reading order | yes | from the HTML 0/0, reported 0/0 |
| user cost shuffled /products/: HTML bytes | yes | regenerated 1932, reported 1932 |
| user cost shuffled /products/: fields out of reading order | yes | from the HTML 0/0, reported 0/0 |
| user cost shuffled /products/p1: HTML bytes | yes | regenerated 2910, reported 2910 |
| user cost shuffled /products/p1: fields out of reading order | yes | from the HTML 10/10, reported 10/10 |
| user cost shuffled /products/p2: HTML bytes | yes | regenerated 2891, reported 2891 |
| user cost shuffled /products/p2: fields out of reading order | yes | from the HTML 10/10, reported 10/10 |
| user cost shuffled /products/p3: HTML bytes | yes | regenerated 2898, reported 2898 |
| user cost shuffled /products/p3: fields out of reading order | yes | from the HTML 10/10, reported 10/10 |
| user cost shuffled /products/p4: HTML bytes | yes | regenerated 2904, reported 2904 |
| user cost shuffled /products/p4: fields out of reading order | yes | from the HTML 10/10, reported 10/10 |
| user cost shuffled /products/p5: HTML bytes | yes | regenerated 2916, reported 2916 |
| user cost shuffled /products/p5: fields out of reading order | yes | from the HTML 10/10, reported 10/10 |
| user cost shuffled /products/p6: HTML bytes | yes | regenerated 2903, reported 2903 |
| user cost shuffled /products/p6: fields out of reading order | yes | from the HTML 10/10, reported 10/10 |
| user cost shuffled /articles/a1: HTML bytes | yes | regenerated 2327, reported 2327 |
| user cost shuffled /articles/a1: fields out of reading order | yes | from the HTML 5/5, reported 5/5 |
| user cost shuffled /articles/a2: HTML bytes | yes | regenerated 2339, reported 2339 |
| user cost shuffled /articles/a2: fields out of reading order | yes | from the HTML 5/5, reported 5/5 |
| user cost honeypot /: HTML bytes | yes | regenerated 1623, reported 1623 |
| user cost honeypot /: fields out of reading order | yes | from the HTML 0/0, reported 0/0 |
| user cost honeypot /products/: HTML bytes | yes | regenerated 1655, reported 1655 |
| user cost honeypot /products/: fields out of reading order | yes | from the HTML 0/0, reported 0/0 |
| user cost honeypot /products/p1: HTML bytes | yes | regenerated 2463, reported 2463 |
| user cost honeypot /products/p1: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost honeypot /products/p2: HTML bytes | yes | regenerated 2444, reported 2444 |
| user cost honeypot /products/p2: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost honeypot /products/p3: HTML bytes | yes | regenerated 2451, reported 2451 |
| user cost honeypot /products/p3: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost honeypot /products/p4: HTML bytes | yes | regenerated 2457, reported 2457 |
| user cost honeypot /products/p4: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost honeypot /products/p5: HTML bytes | yes | regenerated 2469, reported 2469 |
| user cost honeypot /products/p5: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost honeypot /products/p6: HTML bytes | yes | regenerated 2456, reported 2456 |
| user cost honeypot /products/p6: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost honeypot /articles/a1: HTML bytes | yes | regenerated 1970, reported 1970 |
| user cost honeypot /articles/a1: fields out of reading order | yes | from the HTML 0/5, reported 0/5 |
| user cost honeypot /articles/a2: HTML bytes | yes | regenerated 1982, reported 1982 |
| user cost honeypot /articles/a2: fields out of reading order | yes | from the HTML 0/5, reported 0/5 |
| user cost poisoned /: HTML bytes | yes | regenerated 1564, reported 1564 |
| user cost poisoned /: fields out of reading order | yes | from the HTML 0/0, reported 0/0 |
| user cost poisoned /products/: HTML bytes | yes | regenerated 1596, reported 1596 |
| user cost poisoned /products/: fields out of reading order | yes | from the HTML 0/0, reported 0/0 |
| user cost poisoned /products/p1: HTML bytes | yes | regenerated 2863, reported 2863 |
| user cost poisoned /products/p1: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost poisoned /products/p2: HTML bytes | yes | regenerated 2869, reported 2869 |
| user cost poisoned /products/p2: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost poisoned /products/p3: HTML bytes | yes | regenerated 2870, reported 2870 |
| user cost poisoned /products/p3: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost poisoned /products/p4: HTML bytes | yes | regenerated 2864, reported 2864 |
| user cost poisoned /products/p4: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost poisoned /products/p5: HTML bytes | yes | regenerated 2869, reported 2869 |
| user cost poisoned /products/p5: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost poisoned /products/p6: HTML bytes | yes | regenerated 2870, reported 2870 |
| user cost poisoned /products/p6: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost poisoned /articles/a1: HTML bytes | yes | regenerated 2388, reported 2388 |
| user cost poisoned /articles/a1: fields out of reading order | yes | from the HTML 0/5, reported 0/5 |
| user cost poisoned /articles/a2: HTML bytes | yes | regenerated 2377, reported 2377 |
| user cost poisoned /articles/a2: fields out of reading order | yes | from the HTML 0/5, reported 0/5 |
| user cost tarpit /: HTML bytes | yes | regenerated 1598, reported 1598 |
| user cost tarpit /: fields out of reading order | yes | from the HTML 0/0, reported 0/0 |
| user cost tarpit /products/: HTML bytes | yes | regenerated 1630, reported 1630 |
| user cost tarpit /products/: fields out of reading order | yes | from the HTML 0/0, reported 0/0 |
| user cost tarpit /products/p1: HTML bytes | yes | regenerated 2438, reported 2438 |
| user cost tarpit /products/p1: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost tarpit /products/p2: HTML bytes | yes | regenerated 2419, reported 2419 |
| user cost tarpit /products/p2: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost tarpit /products/p3: HTML bytes | yes | regenerated 2426, reported 2426 |
| user cost tarpit /products/p3: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost tarpit /products/p4: HTML bytes | yes | regenerated 2432, reported 2432 |
| user cost tarpit /products/p4: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost tarpit /products/p5: HTML bytes | yes | regenerated 2444, reported 2444 |
| user cost tarpit /products/p5: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost tarpit /products/p6: HTML bytes | yes | regenerated 2431, reported 2431 |
| user cost tarpit /products/p6: fields out of reading order | yes | from the HTML 0/10, reported 0/10 |
| user cost tarpit /articles/a1: HTML bytes | yes | regenerated 1945, reported 1945 |
| user cost tarpit /articles/a1: fields out of reading order | yes | from the HTML 0/5, reported 0/5 |
| user cost tarpit /articles/a2: HTML bytes | yes | regenerated 1957, reported 1957 |
| user cost tarpit /articles/a2: fields out of reading order | yes | from the HTML 0/5, reported 0/5 |
| user cost shuffled: screenshots identical to baseline pixel for pixel when 0% is reported | yes | 0 of 10 pages differ; reported max 0.0% |
| user cost shuffled: axe-core violations | yes | from the axe report 0, reported 0 |
| user cost shuffled: Lighthouse score change (median of runs, mean over pages) | yes | recounted -0.1, reported -0.1 |
| user cost shuffled: Lighthouse fcp_ms change (median of runs, mean over pages) | yes | recounted 0.08749999999998863, reported 0.0875 |
| user cost shuffled: Lighthouse lcp_ms change (median of runs, mean over pages) | yes | recounted 0.08749999999998863, reported 0.0875 |
| user cost shuffled: Lighthouse tti_ms change (median of runs, mean over pages) | yes | recounted 10.720844999999997, reported 10.7208 |
| user cost honeypot: screenshots identical to baseline pixel for pixel when 0% is reported | yes | 0 of 10 pages differ; reported max 0.0% |
| user cost honeypot: axe-core violations | yes | from the axe report 0, reported 0 |
| user cost honeypot: Lighthouse score change (median of runs, mean over pages) | yes | recounted 0, reported 0.0 |
| user cost honeypot: Lighthouse fcp_ms change (median of runs, mean over pages) | yes | recounted 0.2919499999999971, reported 0.29195 |
| user cost honeypot: Lighthouse lcp_ms change (median of runs, mean over pages) | yes | recounted 0.2919499999999971, reported 0.29195 |
| user cost honeypot: Lighthouse tti_ms change (median of runs, mean over pages) | yes | recounted -8.597250000000008, reported -8.59725 |
| user cost poisoned: screenshots identical to baseline pixel for pixel when 0% is reported | yes | 0 of 10 pages differ; reported max 0.0% |
| user cost poisoned: fakes stay on screen at least the swap delay and end before the screenshot | yes | longest 2.0326 s; swap delay 2 s, screenshot at 3.0 s |
| user cost poisoned: axe-core violations | yes | from the axe report 0, reported 0 |
| user cost poisoned: Lighthouse score change (median of runs, mean over pages) | yes | recounted -0.1, reported -0.1 |
| user cost poisoned: Lighthouse fcp_ms change (median of runs, mean over pages) | yes | recounted 1.3556600000000116, reported 1.35566 |
| user cost poisoned: Lighthouse lcp_ms change (median of runs, mean over pages) | yes | recounted 1.3556600000000116, reported 1.35566 |
| user cost poisoned: Lighthouse tti_ms change (median of runs, mean over pages) | yes | recounted 15.396150000000024, reported 15.3962 |
| user cost tarpit: screenshots identical to baseline pixel for pixel when 0% is reported | yes | 10 of 10 pages differ; reported max 0.0146484% |
| user cost tarpit: axe-core violations | yes | from the axe report 0, reported 0 |
| user cost tarpit: Lighthouse score change (median of runs, mean over pages) | yes | recounted 0, reported 0.0 |
| user cost tarpit: Lighthouse fcp_ms change (median of runs, mean over pages) | yes | recounted 0.010185000000012679, reported 0.010185 |
| user cost tarpit: Lighthouse lcp_ms change (median of runs, mean over pages) | yes | recounted 0.010185000000012679, reported 0.010185 |
| user cost tarpit: Lighthouse tti_ms change (median of runs, mean over pages) | yes | recounted 28.057175000000065, reported 28.0572 |
