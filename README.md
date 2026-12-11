# Benchmarking Defenses Against Web Scrapers

**Benchmarking Defenses Against Automated and LLM-Based Web Scraping: DOM Shuffling, Honeypot Elements, Live DOM Poisoning, and Tarpits**

- **Author:** Joseph Evenson
- **Track:** Blue Track (Research)
- **Course:** CSCI 5360 Web Technologies, Saint Louis University, Fall 2026
- **Status (Dec 11): complete.**
  - **Experiments:** complete and reproduced (clean rerun Nov 30, D130). All four defenses and scrapers (a)–(d) were measured: 57 scraper runs, plus 3 supplementary runs of (c) on the tarpit (Dec 7, D158). User cost, Tests 1–7 and the false-positive check pass. Scraper (e) was dropped at Cut-line 2 (D128).
  - **Deliverables:** the poster was presented in class on Dec 10 (D165). The final report is [`report/main.pdf`](report/main.pdf) with its LaTeX source (Dec 11, D174). The commit to grade is tagged `final-submission`.
  - **Left:** submitting the report and the links by **Dec 12**.
- **Results:** see [Results at a glance](#results-at-a-glance). **Grading:** see [For the grader](#for-the-grader). To reproduce everything, see [Reproduce the results](#reproduce-the-results).

This project builds a small local test site and four scrapers, from a plain HTML parser to an LLM and an adaptive browser scraper, adds simple versions of four page-level defenses, and measures which defenses stop which scrapers and what each defense costs real users in speed, visual fidelity, and accessibility.

> Everything runs locally on one laptop against a synthetic site on `localhost`. No real or third-party websites are scraped, and no personal data is used.

---

## Research question

As stated in the midterm: which of four page-level defenses (DOM shuffling, honeypot links, live DOM poisoning, and an optional tarpit) stop which of four scrapers of increasing capability, and what does each defense cost real visitors in speed, visual fidelity, and accessibility?

**Hypothesis (capability matching):** a defense lowers a scraper's accuracy only if the scraper lacks the capability that the defense targets. No single defense is expected to stop all four scrapers.

---

## Defenses

| Defense | How it works | Tier |
|---|---|---|
| **DOM shuffling** | Scrambles label and value elements in the HTML source with a seeded shuffle, then restores the on-screen order with the CSS `order` property in a flex layout. | Essential |
| **Honeypot link** | Adds one `display:none` link per page that points to a trap path. Any request to the trap path is logged as a hit. | Essential |
| **Live DOM poisoning** | Puts a same-format fake value in the HTML for each field. A page script waits 2 seconds, fetches the real values from a per-page JSON file, and swaps them in. | Ambitious |
| **Tarpit** | A visible footer link ("Archive") leads into a `/maze/<hash>` route that returns generated filler pages, each with 5 links to more maze pages, after a 2-second delay. `/maze/` is disallowed in `robots.txt`, so only crawlers that ignore it walk in. | If time permits |

## Scrapers

| Scraper | How it works | Tier |
|---|---|---|
| **(a) Raw HTML** | HTTP client (requests) and HTML parser (Beautiful Soup). Crawls from the home page and takes the text after each label in source order. | Essential |
| **(b) Browser** | Playwright with headless Chromium, so page scripts run. Takes the page's HTML right after the load event and reads it with (a)'s rule. | Essential |
| **(c) LLM** | Opens each page in Chromium like (b), takes the visible text of its main content, and sends it to a local model through Ollama at temperature 0; parses a JSON reply. Model: `llama3.2:3b` (chosen Nov 17 after timing three models). | Ambitious |
| **(d) Adaptive** | Playwright. Waits for 3 seconds without DOM changes (10-second timeout), ignores hidden elements (hidden links too), and sorts fields by computed CSS order. No AI model. | Ambitious |
| ~~**(e) Vision**~~ | Planned: a screenshot of each listed page sent to a local vision model. **Dropped at Cut-line 2 and not built** (D128): a vision model on the CPU-only laptop was too slow. | Ambitious |

## Results at a glance

From the clean rerun (Nov 30, commit `c335368`, 57 runs) plus the supplementary runs of (c) on the tarpit (Dec 7, 3 runs). Each cell is the mean of 3 runs.

**Accuracy:** the share of the 70 answers each scraper got right. *Stops* means accuracy fell below 10%; *reduces* means a smaller drop; no label means no effect.

| Scraper | No defense | Shuffling | Honeypot | Poisoning | Tarpit |
|---|---|---|---|---|---|
| (a) Raw HTML | 100% | 5.7% (stops) | 100% | 0% (stops) | 100% |
| (b) Browser | 100% | 5.7% (stops) | 100% | 0% (stops) | 100% |
| (c) LLM | 100% | 68.1% (reduces) | 100% | 0% (stops) | 100% |
| (d) Adaptive | 100% | 100% | 100% | 100% | 100% |

**Detection:** the two traps leave accuracy alone and catch scrapers instead. The tarpit runs ignored robots.txt. Scrapers that obey it never enter (Test 6).

| Scraper | Honeypot caught it | Tarpit caught it | Time lost in the tarpit per run |
|---|---|---|---|
| (a) Raw HTML | 3 of 3 runs | 3 of 3 runs | 10.1 s |
| (b) Browser | 3 of 3 runs | 3 of 3 runs | 10.1 s |
| (c) LLM | 3 of 3 runs | 3 of 3 runs (Dec 7) | 10.1 s |
| (d) Adaptive | 0 of 3 runs | 3 of 3 runs | 22.2 s |

**Cost to visitors:** each defense against the undefended site. The screenshots were taken after a 3 s wait, so poisoning's first 2 s of fake values are counted separately.

| Defense | Load-time change (LCP) | Fields out of reading order | Fake values on screen | Looks the same once loaded (SSIM) | axe-core violations | HTML size | Simulated visitors trapped |
|---|---|---|---|---|---|---|---|
| Shuffling | +0.09 ms | 70 of 70 | none | 1.000 | 0 | +21.2% | — |
| Honeypot | +0.29 ms | 0 of 70 | none | 1.000 | 0 | +2.8% | 0 of 20 |
| Poisoning | +1.36 ms | 0 of 70 | 2.03 s | 1.000 | 0 | +17.5% | — |
| Tarpit | +0.01 ms | 0 of 70 | none | 0.999 (its visible link) | 0 | +1.6% | 15 of 20 |

**Speed:** time per page on the undefended site was 0.014 s for (a), 0.020 s for (b), 3.04 s for (d) and 5.03 s for (c). So (d) is about 200× slower than (a), and (c) about 350×.

**Main finding:** every defense has a scraper skill that beats it:

| Defense | Beaten by |
|---|---|
| Shuffling | Reading in on-screen order |
| Poisoning | Waiting |
| Honeypot | Skipping hidden links |
| Tarpit | Obeying robots.txt |

Shuffling and poisoning stopped the raw HTML (a) and browser (b) scrapers, poisoning also stopped the LLM scraper (c), and the honeypot caught (a)–(c). But the adaptive scraper (d) has the first three skills, so it still got 100% accuracy against all four defenses. The honeypot never caught it; the tarpit did, but only because it was set to ignore robots.txt. The capability-matching prediction held in all 15 cells it covered (the cell-by-cell check in the Dec 5 report draft, D132).

**Checks:**
- The independent recount agrees in 936 of 936 checks for the rerun, and 856 of 856 with the (c) tarpit runs.
- The clean rerun matched 18 of 19 cells exactly. The exception is (c) on shuffled: 47, 48 and 48 fields against 48, 49 and 49, with the same verdict.
- Tests 1–7 and the false-positive check pass.

**Where the numbers come from:**
- [`results/rerun-comparison/comparison.md`](results/rerun-comparison/comparison.md) and [`results/2026-12-07-comparison/comparison.md`](results/2026-12-07-comparison/comparison.md);
- [`results/rerun-results/summary.md`](results/rerun-results/summary.md);
- [`results/rerun-user-cost/report.md`](results/rerun-user-cost/report.md).

[`results/README.md`](results/README.md) says which folder holds what.

## Final deliverables

From the course's final-project handout: the poster session is in class (Dec 10), and everything else is due **Dec 12**.

| Deliverable | Where |
|---|---|
| Code and instructions | This repository: [For the grader](#for-the-grader), [Setup](#setup), [Reproduce the results](#reproduce-the-results), [Usage](#usage) |
| Commit to grade | The tag [`final-submission`](https://github.com/josephevenson08/Benchmarking-Defenses-against-Webscrapers-local-test/tree/final-submission) |
| Technical report | [`report/main.pdf`](report/main.pdf) with its LaTeX source [`report/main.tex`](report/main.tex) and figure (`report/figures/`): the author's final report under the handout's four headings, plus references and an appendix, including the poster-session feedback (D173, D174) |
| Poster PDF | [`poster/poster.pdf`](poster/poster.pdf), the author's final file (D165). Its QR code links here |
| Editable poster | [`poster/poster.pptx`](poster/poster.pptx) |
| AI-use record | [`Claude-chat-keeper.md`](Claude-chat-keeper.md) and [AI assistance](#ai-assistance) |

## For the grader

**Install** (Node.js 22.19 or newer, Python 3.11; on Windows, activate the venv with `.venv\Scripts\Activate.ps1`):

```
git clone https://github.com/josephevenson08/Benchmarking-Defenses-against-Webscrapers-local-test.git
cd Benchmarking-Defenses-against-Webscrapers-local-test
git checkout final-submission
npm ci
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
```

Ollama with `llama3.2:3b` is needed only to re-run scraper (c) from scratch.

**What you should see.** Outputs go to a `check/` folder, which git ignores. Create it first with `mkdir check`.

1. **The unit tests pass.**

   ```
   npm test
   python -m unittest discover -s scoring/tests -t .
   python -m unittest discover -s measurement/tests -t .
   ```

   Expect 30 passing Node tests, 36 scoring tests and 78 measurement tests, all OK.

2. **The main table rebuilds from the raw outputs in about 5 seconds.** This is the accuracy grid: the report's main table and the poster's Fig. 4.
   - **Inputs:**
     - every run's raw scraper output and the server's request logs: `results/rerun-runs`, `results/rerun-tarpit` and `results/2026-12-07-c-tarpit`;
     - the cost-to-visitors file, `results/rerun-user-cost/cost.csv`;
     - the false-positive report.

   ```
   python scoring/results.py results/rerun-runs results/rerun-tarpit results/2026-12-07-c-tarpit --out check/results
   python measurement/compare.py --cells check/results/cells.csv --cost results/rerun-user-cost/cost.csv --false-positives results/2026-11-30-false-positive/report.json --out check/comparison
   git diff --no-index --ignore-cr-at-eol check/comparison/comparison.md results/2026-12-07-comparison/comparison.md
   git diff --no-index --ignore-cr-at-eol check/results/cells.csv results/2026-12-07-results-all/cells.csv
   ```

   Both `git diff` lines should print nothing: the rebuilt tables are identical to the committed ones. `check/comparison/1-accuracy.png` is the accuracy grid as a figure. The table is in [Results at a glance](#results-at-a-glance).

3. **The independent recount agrees.** It recounts every field from the raw files without the scoring code:

   ```
   python measurement/cross_check.py --runs results/rerun-runs results/rerun-tarpit results/2026-12-07-c-tarpit --results results/2026-12-07-results-all --out check/cross-check
   ```

   It should report "856 of 856 checks agree".

4. **One defense, live, in under a minute.** Use two terminals.

   ```
   npm run generate -- shuffled
   npm run serve -- shuffled
   ```

   In the first terminal, generate the shuffled site and serve it. Open http://127.0.0.1:3000/products/p1: it looks like a normal product page, but its page source is scrambled.

   ```
   python scrapers/a_raw_html.py --run-id demo --out check/demo-a.json
   python scoring/score.py check/demo-a.json
   ```

   In the second terminal, run scraper (a) and score it. Expect `accuracy 4/70 = 0.057`: shuffling stops it.

5. **Optional: the whole experiment from scratch.** It takes about 1.5 hours and needs Ollama. Follow [Reproduce the results](#reproduce-the-results). That section also says which numbers must match exactly (accuracy, detections, reading order) and which vary with the machine (times, Lighthouse).

---

## Test site

One data list is the only source of site content and also the answer key for scoring:

- **6 products × 10 fields:** name, brand, category, price, SKU, rating, review count, availability, release date, description
- **2 articles × 5 fields:** title, author, publish date, tags, summary

That gives **70 scored fields**. A page generator turns the data list into a 10-page static site for each condition: `baseline`, `shuffled`, `honeypot`, `poisoned` and `tarpit`. The home page links to a products page, which lists the 6 product pages, and directly to the 2 article pages. Each item page shows its fields as label-and-value rows. Link text and page titles never contain a scored value, so each value appears only in its own row.

An Express server on `localhost:3000` serves one condition at a time, serves `robots.txt`, and logs every request. Each scraper puts its run ID in the `User-Agent` header as `run=<id>`, so every logged request maps back to a run.

## Architecture

```mermaid
flowchart TB
    DL[("Data list<br/>(ground truth)")] --> GEN["Page generator + defenses<br/>(Node.js)"]
    GEN --> COND[("Condition folders<br/>+ fake-values file")]
    COND --> SRV["Express server + request logger<br/>localhost:3000"]
    RUN["Experiment runner<br/>(Python)"] -->|starts server per condition| SRV
    RUN -->|launches 3 runs per scraper| SCR["Scrapers (a)–(d)<br/>(Python, Playwright)"]
    SCR -->|HTTP / headless Chromium| SRV
    SCR -.->|"(c) only"| OLL["Ollama<br/>localhost:11434"]
    SRV --> LOG[("Request log")]
    SCR --> OUT[("Scraper output JSON")]
    DL --> SCORE["Scoring script"]
    COND --> SCORE
    LOG --> SCORE
    OUT --> SCORE
    SCORE --> RES[("Results tables (CSV)")]
    COST["User-cost runner<br/>pixel-diff, Lighthouse, axe-core"] --> RES
    RES --> CHK["Comparison tables and figures<br/>+ independent recount"]
```

All storage is plain files (JSON, CSV, and logs). There is no database. Scraper (e) was planned to use Ollama too, but it was dropped (D128).

| Layer | Technology |
|---|---|
| Test site | Node.js, Express |
| Scrapers | Python, Playwright, an HTTP client and HTML parser |
| Local model for (c) | Ollama (CPU) with `llama3.2:3b` |
| User-cost measures | Lighthouse, axe-core, pixelmatch |
| Scoring and analysis | Python (JSON and CSV) |

---

## Metrics

| Metric | Definition | What it answers |
|---|---|---|
| **Accuracy** | correct fields / 70 (missing or malformed fields count as wrong) | Does a defense stop a scraper? |
| **Fake-value rate** | fields equal to that page's fake value / 70 | Was the scraper blocked, or fooled? |
| **Honeypot hits** | trap-path requests that carry the run's ID | Does the scraper follow hidden links? |
| **Time per page** | crawl seconds / pages fetched | How much time does the scraper spend, and what does it cost the server? |
| **User cost** | pixel-diff %, Lighthouse median, axe-core violations, reading-order mismatch rate | What does the defense cost real visitors? |

A defense **stops** a scraper when accuracy falls below 10%. Raw accuracy is always reported as well.

**The three measures the report uses** (after the Nov 23 scrum meeting, D118): the report compares the scrapers and defenses against each other with just three measures, and leaves the comparison with published research for later.

1. **Accuracy (recall):** share of the 70 fields each scraper got right on each site. It shows what shuffling and poisoning do.
2. **Detection rate:** share of a scraper's runs that the honeypot or the tarpit caught. It shows the trap defenses, which don't lower accuracy.
3. **Cost to visitors:** one row per defense, with the load-time change (Lighthouse LCP), the fields out of reading order, and the seconds of fake values on screen.

`measurement/compare.py` makes the accuracy grid, the detection chart and the three tables: `results/rerun-comparison` for the clean rerun's 57 runs, and `results/2026-12-07-comparison` with the 3 supplementary (c) tarpit runs added. The other metrics below are still computed in `cells.csv` and `cost.csv`.

**Standard, comparable metrics** (added after the Nov 16 scrum meeting, so the results can be read against published work). Each is used by a published study; see [`docs/metrics-plan.md`](docs/metrics-plan.md) for the definitions, sources and a related-work table.

| Metric | Definition | Used by |
|---|---|---|
| **Recall, precision, F1** (per field) | Recall = correct ÷ 70 (the same number as accuracy); precision = correct ÷ fields returned; F1 combines them | WebCloak (scraping recall and precision); FreeDOM / SWDE (F1) |
| **Extraction success rate** (per run) | Share of runs with all 70 fields correct | Beyond BeautifulSoup |
| **Relative reduction** | 1 − score with the defense ÷ score without | WebCloak (recall before → after) |
| **Detection, evasion and false-positive rates** (honeypot) | Scraper runs caught ÷ runs; 1 − detection; trap hits by a human-like visitor that clicks only visible links | Shy Guys; FP-Inconsistent |
| **SSIM**, Lighthouse changes, HTML size | Visual similarity to baseline; change in score, FCP, LCP, TTI; page weight against baseline | Wang et al. (SSIM); WebCloak (Lighthouse, HTML size) |

What scrapers write, and how the scoring script decides a value is correct, is defined in [`docs/scraper-output.md`](docs/scraper-output.md).

## Experiment design

- **Grid as run:** scrapers (a)–(d) on `baseline`, `shuffled`, `honeypot` and `poisoned` (16 cells), plus (a), (b) and (d) on `tarpit` with robots.txt ignored (3 cells): 19 cells × 3 runs = **57 scraper runs**. A supplementary run of (c) on `tarpit` (3 runs, Dec 7, D158) makes 60. Scraper (e) was dropped (D128).
- **How the grid changed:** the Nov 16 re-plan made the Essential grid (a)–(d) on `baseline`, `shuffled` and `honeypot` (36 runs). Poisoning and the tarpit were added because (c) and (d) finished early (D106, D112, D122).
- **Baseline gate:** a scraper must reach at least 90% accuracy on `baseline` before any of its defended runs count.
- **Reporting:** mean and min–max over 3 runs per cell. A difference smaller than the baseline min–max range is not counted as an effect.
- **User cost:** measured once per condition on the same 10 pages, with screenshots taken after a 3-second wait and Lighthouse run 5 times per page (median reported).

---

## Repository layout

```
data/          items.json: the data list (the site's content and the answer key; scrapers never read it)
               fields.json: the field labels scrapers may read
docs/          scraper output format and matching rules; the metrics plan and related-work table
site/          page generator, Express server and request logger, Node tests
site/defenses/ one file per defense: shuffled.js, honeypot.js, poisoned.js, tarpit.js
scrapers/      a_raw_html.py, b_browser_text.py, c_llm_text.py (its prompt is in the file), d_adaptive.py
scoring/       scoring script, results tables (results.py), the Test 2 fixture and tests
measurement/   experiment runner, user-cost runner, Tests 1 and 3–7, false-positive check,
               comparison, figures, independent recount, model timing, and their tests
results/       one folder per experiment (outputs, request logs, CSVs, manifest); see results/README.md
poster/        the final poster (poster.pptx, poster.pdf, poster-preview.png) and earlier drafts
               (options/ holds the five designs, poster-v1-template-style.* the first draft)
conditions/    generated sites, one folder per condition (rebuilt by the generator, not committed)
logs/          request logs from the server (not committed)
config.json    port, page cap, delays, seed, runs per cell, trap path
package.json, requirements.txt   pinned Node and Python packages
SCHEDULE.md    the day-by-day plan and what happened on each day
report/       the technical report: LaTeX source, figures, compiled PDF
CLAUDE.md, Claude-chat-keeper.md, .claude/   the AI-use rules, the AI-use log, and the hooks that keep it filled in
```

## Setup

Requirements:

- Node.js 22.19 or newer, and npm (`package.json` pins every package)
- Python 3.11 and pip, in a virtual environment (`requirements.txt` pins every package)
- Playwright for Python with Chromium (for scrapers (b)–(d); pinned in `requirements.txt`)
- Ollama with `llama3.2:3b`, only for scraper (c)

Install:

```bash
npm ci
pip install -r requirements.txt
python -m playwright install chromium   # downloads the browser Playwright uses (about 150 MB)
```

## Reproduce the results

The midterm's reproducibility manifest (§5): the machine, the versions, and every step in order. Each runner and user-cost folder also saves its own `manifest.json`, with the commit, `config.json` and the versions.

### The machine and versions used

| Item | Used for the results |
|---|---|
| Laptop | Intel Core i7-1165G7 @ 2.80 GHz, 16 GB RAM (3200 MT/s), Intel Iris Xe graphics, no GPU used |
| OS | Windows (`Windows-10-10.0.26300`, as Python reports it); the project folder was inside OneDrive |
| Python | 3.11.9, with `requirements.txt` (requests 2.34.2, beautifulsoup4 4.15.0, playwright 1.63.0, matplotlib 3.11.2) |
| Node.js | v24.13.1, with `package.json` (express 5.2.1, lighthouse 13.6.0, axe-core 4.14.0, pixelmatch 7.2.0) |
| Browser | Playwright's Chromium, installed by `python -m playwright install chromium` |
| Ollama and model | Ollama 0.40.16; `llama3.2:3b`, digest `a80c4f17acd55265feec403c7aef86be0c25983ab279d83f3bcd3abbcb5b8b72` (temperature 0) |
| Settings and seed | `config.json`: seed 20261021, page cap 15, 2 s poisoning swap, 3 s quiet wait for (d), 5 s request timeout; the tarpit's delay is 2 s (`site/defenses/tarpit.js`) |

### Step by step (about 1.5 hours, mostly (c) and Lighthouse)

Run one step at a time, with nothing else running, since timings are measured. In PowerShell, start each new terminal with `.venv\Scripts\Activate.ps1`.

1. **Get the code and install** (in a new folder):
   ```
   git clone https://github.com/josephevenson08/Benchmarking-Defenses-against-Webscrapers-local-test.git
   cd Benchmarking-Defenses-against-Webscrapers-local-test
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   python -m playwright install chromium
   npm ci
   ollama pull llama3.2:3b
   ```
   `ollama list` should show `llama3.2:3b` with ID `a80c4f17acd5`.
2. **Unit tests:**
   ```
   npm test
   python -m unittest discover -s scoring/tests -t .
   python -m unittest discover -s measurement/tests -t .
   ```
3. **The checks** (each writes `results/<date>-<name>/report.md`; each should PASS):
   ```
   python measurement/test1.py
   python measurement/test3.py
   python measurement/test4.py
   python measurement/test5.py
   python measurement/test6.py
   python measurement/test7.py --scrapers a b c d
   python measurement/false_positive.py
   ```
   Then quit Ollama and run `python measurement/test7_model.py` (it uses Ollama's port), and start Ollama again.
4. **The scraper runs** (57 runs; the first command takes the longest because of (c)):
   ```
   python measurement/run_experiment.py --scrapers a b c d --conditions baseline shuffled honeypot poisoned --out results/rerun-runs
   python measurement/run_experiment.py --scrapers a b d --conditions tarpit --robots ignore --out results/rerun-tarpit
   ```
   Optional, the supplementary check (D158; about 5 minutes, Ollama running):
   ```
   python measurement/run_experiment.py --scrapers c --conditions tarpit --robots ignore --out results/2026-12-07-c-tarpit
   ```
5. **The results tables:**
   ```
   python scoring/results.py results/rerun-runs results/rerun-tarpit --out results/rerun-results
   ```
6. **Cost to visitors** (about 35 minutes):
   ```
   python measurement/user_cost.py --conditions shuffled honeypot poisoned tarpit --out results/rerun-user-cost
   ```
7. **The comparison and the independent recount:**
   ```
   python measurement/compare.py --cells results/rerun-results/cells.csv --cost results/rerun-user-cost/cost.csv --false-positives results/<date>-false-positive/report.json --out results/rerun-comparison
   python measurement/cross_check.py --runs results/rerun-runs results/rerun-tarpit --results results/rerun-results --cost results/rerun-user-cost --out results/rerun-cross-check
   ```
   With the supplementary (c) runs added (60 runs):
   ```
   python scoring/results.py results/rerun-runs results/rerun-tarpit results/2026-12-07-c-tarpit --out results/2026-12-07-results-all
   python measurement/compare.py --cells results/2026-12-07-results-all/cells.csv --cost results/rerun-user-cost/cost.csv --false-positives results/2026-11-30-false-positive/report.json --out results/2026-12-07-comparison
   python measurement/cross_check.py --runs results/rerun-runs results/rerun-tarpit results/2026-12-07-c-tarpit --results results/2026-12-07-results-all --out results/2026-12-07-c-tarpit-cross-check
   ```

### What should match

Compare `results/rerun-results/cells.csv` with `results/2026-11-25-results-all/cells.csv`, and `results/rerun-comparison/comparison.md` with `results/2026-11-27-comparison/comparison.md`.

- **Must match exactly:**
  - correct fields per run, and so every accuracy, verdict and drop;
  - fakes per run;
  - honeypot hits and detection rates;
  - maze pages per run;
  - reading order, HTML size and axe-core results.

  The site, the fakes and the shuffles come from the fixed seed. (c) runs at temperature 0, and on Nov 18 it gave 48 or 49 of 70 on the shuffled site in different runs.
- **Will differ a little:** times (time per page, seconds trapped) and Lighthouse numbers, which depend on the machine and what else is running. A change smaller than the baseline's own run-to-run spread doesn't count (§5).
- **The cross-check** should report every check agreeing.

## Usage

```bash
npm run generate -- baseline   # writes conditions/baseline/: 10 pages and robots.txt
npm run serve -- baseline      # serves it at http://127.0.0.1:3000 and logs to logs/requests.jsonl
npm test                       # checks for the generator and server
```

**Defenses** plug into the generator as one file per condition in `site/defenses/` (for example `shuffled.js` → `npm run generate -- shuffled`). Each page gets a seed from `config.json`, saved in the condition's manifest. See [`site/defenses/README.md`](site/defenses/README.md).

**Scoring a run** (Python, from the project folder, with the venv active):

```bash
python scoring/score.py <scraper output.json> [--fakes fakes.json] [--records records.csv] [--json]
python -m unittest discover -s scoring/tests -t .   # 36 checks, including the hand-calculated Test 2
```

The scoring rules and the output format scrapers must write are in [`docs/scraper-output.md`](docs/scraper-output.md).

**Pixel difference** between a condition and the baseline (Test 4; Node and Python, venv active):

```bash
npm run generate -- baseline
npm run generate -- shuffled
python measurement/screenshots.py baseline --out results/dev/screens/baseline   # 10 full-page PNGs, 1280x800 viewport, 3 s wait
python measurement/screenshots.py shuffled --out results/dev/screens/shuffled
npm run pixel-diff -- results/dev/screens/baseline results/dev/screens/shuffled --diff-dir results/dev/screens/diff --limit 1
python -m unittest discover -s measurement/tests -t .
```

**Test 4** in one command (regeneration hashes, source order, pixel difference; writes `results/<date>-test4/` with `report.md`, the screenshots, `pairs.html` for the by-eye check and a `by-eye.md` to fill in):

```bash
python measurement/test4.py
```

**Test 7**, the crawl part, in one command. It serves a small test site on a free port: a 404 link, a link cycle, and a page that answers only after 12 s, longer than the scrapers' timeout. Each scraper crawls it twice: with page cap 15 it must record the 404 and the timeout, keep going, and visit every page once; with page cap 3 it must stop after 3 pages. It writes `results/<date>-test7/`:

```bash
python measurement/test7.py                      # (a) and (b)
python measurement/test7.py --scrapers a b c     # (c) too (the test pages make no model calls)
```

**Test 7, the fake-model part for (c):** a fake Ollama answers each product or article page differently: not JSON, a list, a missing field, no answer for 125 s, or a good answer. (c) must record `invalid_json`, `missing_key` and `model_timeout` and keep going. A second short run with no model at all must record `model_error`. **Quit Ollama first**, since the fake uses its port (11434); start it again afterwards. About 2 minutes; writes `results/<date>-test7-model/`:

```bash
python measurement/test7_model.py
```

**False-positive check** for the trap defenses: a human-like visitor clicks only links a person can see, at random, 20 sessions of 6 clicks on each trap site. The honeypot should never catch it (false-positive rate 0%). The tarpit's entrance is a visible link, so its rate is reported. About 4 minutes; writes `results/<date>-false-positive/`:

```bash
python measurement/false_positive.py
```

**Test 6** in one command (starts its own server on port 3100 with a fresh log, sends a trap request and a normal request with run ID `test6` plus one without a User-Agent, and checks the honeypot pages: one hidden trap link each, pixel difference ≤ 1%. Once `site/defenses/tarpit.js` exists it also runs the tarpit part: (a), (b) and (d) obeying robots.txt must never request `/maze/`, and (a) ignoring it must. Writes `results/<date>-test6/`):

```bash
python measurement/test6.py
```

**Test 5** (poisoning hides real values) in one command, once `site/defenses/poisoned.js` exists. It rebuilds `poisoned`, serves it on port 3100 with a fresh log, searches each item page's HTML for its own real values (and the other pages for all 70), and reads each item page in Chromium right after load and 3 s later. Every field should show its fake first and its real value 3 s later. It also checks the fakes file and records when each page swapped; writes `results/<date>-test5/`:

```bash
python measurement/test5.py
```

**Test 3** (the extraction rule): each case in `measurement/fixtures/test3/` is a saved page plus the output worked out by hand (`expected.json`, and `expected-d.json` where (d) should get something different). The cases are a normal page, a shuffled page and a poisoned page; the poisoned case also serves its real values, so its swap works. The script serves each page on its own, runs (a), (b) and (d) on it with `--page-cap 1`, and compares; writes `results/<date>-test3/`:

```bash
python measurement/test3.py
```

**Test 1** (normal workflow): generates baseline, shuffled and honeypot and checks 10 pages and 70 fields in each, then serves the baseline on port 3100 with a fresh log, runs (a) and (b) three times each and scores every run (each must reach 90%); writes `results/<date>-test1/`:

```bash
python measurement/test1.py
```

The screenshots open the generated files directly, so no server is needed. `pixel_diff.mjs` uses pixelmatch with its default settings; if two screenshots differ in size, the extra pixels count as different. `--diff-dir` writes an image per page with the differing pixels marked, for checking by eye.

Settings shared by every part (port, page cap, delays, seed, number of runs, trap path) are in `config.json`.

**Use `127.0.0.1`, not `localhost`, in scraper URLs.** On Windows, the name `localhost` adds about 2 s to every request, which would distort the time-per-page metric.

**Run IDs:** a scraper puts `run=<id>` anywhere in its `User-Agent`, for example `bench-scraper (run=a-baseline-1)`. Requests without one are logged as `unknown`.

**Request log:** each request is one JSON line:

```json
{"timestamp":"2026-10-26T20:03:56.672Z","run_id":"a-baseline-1","path":"/products/p3","status":200,"response_ms":2.153,"honeypot_hit":false,"user_agent":"bench-scraper (run=a-baseline-1)"}
```

**Experiment runner** (venv active; Ollama running if (c) is included):

```
python measurement/run_experiment.py                                   # (a) and (b) × baseline, shuffled, honeypot × 3 runs
python measurement/run_experiment.py --scrapers a b c --out results/2026-11-28-experiment
```

For each condition it rebuilds the site, starts the server on port 3100 with a fresh request log, and runs each scraper 3 times with run IDs like `b-shuffled-2`. It writes `results/<date>-experiment/`:
- `runs/`: each output and what each scraper printed;
- `logs/<condition>.jsonl`;
- `conditions/`: the page lists and seeds;
- `manifest.json`: what ran, exit codes, times, commit, config, tool versions, and Ollama models with digests when (c) runs;
- `summary.md`: a quick accuracy check.

It won't write into a folder that already has files, so earlier runs never get mixed in.

**Results CSV** with the standard metrics, from one or more runner folders (each run must come from only one folder):

```
python scoring/results.py results/2026-11-18-experiment results/2026-11-18-c-all --out results/2026-11-20-results
```

It scores every run with `scoring/score.py` and reads each condition's request log. It writes:
- `results.csv`: one row per run. Accuracy (= recall), precision, F1, complete run, fake-value rate, time per page, page errors, plus page requests, honeypot hits and mean server response time from the log.
- `cells.csv`: one row per scraper and condition. Mean and min–max, extraction success rate, relative reduction against that scraper's baseline, the midterm's verdict (stops, reduces or no effect), the baseline check, and honeypot detection and evasion rates.
- `summary.md`: the cells as a table.

The definitions are at the top of `scoring/results.py` and in [`docs/metrics-plan.md`](docs/metrics-plan.md). A run that crashed is scored as finding nothing and listed as failed.

**User cost** (venv active; run `npm install` once for axe-core and Lighthouse). It compares each condition with the baseline:

```
python measurement/user_cost.py                       # shuffled and honeypot against baseline (about 20 min)
python measurement/user_cost.py --conditions shuffled --lighthouse-runs 1 --out results/dev/user-cost   # a quicker check
```

It opens every page from its files, waits 3 s, and takes a full-page screenshot. It also records where each field's label and value sit on screen. Against the baseline it measures:
- pixel difference;
- SSIM (Wang et al. 2004; 1.0 = identical);
- the reading-order mismatch rate: fields whose label or value is at a different position in the HTML than on screen;
- HTML size per page;
- axe-core accessibility violations, by impact and WCAG level, and how many are new against the baseline;
- Lighthouse (median of 5 runs per page; mobile, simulated throttling, the defaults): performance score, FCP, LCP and TTI as changes from the baseline. For this it serves each condition on port 3200, with its own request log in the results folder, and uses Playwright's Chromium.

It writes `results/<date>-user-cost/`:
- `cost.csv`: one row per condition;
- `pages.csv`: one row per page;
- the screenshots and pixel-diff images;
- `axe-<condition>.json` and `lighthouse-<condition>.json` with every run;
- `report.md` and `manifest.json`.

**Figures and tables** from the results (`pip install -r requirements.txt` adds matplotlib):

```
python scoring/results.py results/2026-11-18-experiment results/2026-11-18-c-all results/2026-11-20-d-all --out results/2026-11-20-results-all
python measurement/figures.py --cells results/2026-11-20-results-all/cells.csv --cost results/2026-11-20-user-cost-full --fields results/2026-11-18-c-all
```

It writes `results/<date>-figures/`:
- `fig1-recall.png`: recall by scraper and site;
- `fig2-reduction.png`: the drop in recall next to WebCloak's published drop;
- `fig3-protection-vs-cost.png`: protection against user cost;
- `fig4-honeypot.png`: honeypot detection;
- `fig5-fields.png`: (c) field by field on the shuffled site;
- `fig6-published.png`: your results next to published ones in the same metrics (drop in recall, success rate, detection rate, load-time cost);
- `tables.md`: Tables 1–4, including the comparison with published work.

**One graph per metric** (recall (accuracy), precision, success rate, drop in recall, detection and evasion rate, SSIM, Lighthouse change, HTML size change), with published values as dashed reference lines where a study reports the same metric:

```
python measurement/metric_graphs.py --cells results/2026-11-20-results-all/cells.csv --cost results/2026-11-20-user-cost-full/cost.csv --out results/<date>-metric-graphs
```

**Cross-check** of the results, recounted from the raw files without the scoring scripts (the matching rules are written again from `docs/scraper-output.md`, and checked first on the hand-counted Test 2 fixture):

```
python measurement/cross_check.py --runs results/2026-11-18-experiment results/2026-11-18-c-all results/2026-11-20-d-all --results results/2026-11-20-results-all --cost results/2026-11-20-user-cost-full
```

It writes `results/<date>-cross-check/report.md`: every check, and the tally for each scraper and defense.

**Model timing for scraper (c)** (Ollama installed and running, at least one model pulled, venv active):

```
python measurement/time_models.py                      # every pulled model, pages p1, p2, a1, 2 timed calls each
python measurement/time_models.py --models gemma3:1b llama3.2:3b --repeats 3
python measurement/time_models.py --no-think qwen3:4b                 # thinking models (Qwen3): answer without writing out reasoning first
```

It reads each page's visible text from the generated baseline site, sends it to Ollama with a fixed timing prompt (temperature 0, replies capped at 400 tokens), and writes `results/<date>-model-timing/`:
- `report.md`: per model, the load time, seconds per page, prompt and reply tokens, the digest, a rough "values found in reply" count, and an estimate for scraper (c)'s 90 page calls;
- `report.json`;
- the raw replies.

The timing prompt is only for comparing speed; scraper (c)'s own prompt is written separately.

---

## Testing

The final results come from the clean rerun on Nov 30 (commit `c335368`).

| Test | What it checks | Final result (Nov 30) |
|---|---|---|
| **1. Normal workflow** | Each condition has 10 pages and 70 scored fields, and (a) and (b) reach at least 90% on baseline in every run. | PASS ([`results/2026-11-30-test1`](results/2026-11-30-test1/report.md)) |
| **2. Metric calculation** | A 70-field fixture (63 correct, 4 wrong, 3 missing; 2 of the wrong values equal the page's fake, 1 is a malformed price) scores accuracy 0.90 and fake-value rate 2/70 ≈ 0.029. | PASS (a scoring unit test, [`scoring/fixtures/test2`](scoring/fixtures/test2/)) |
| **3. Extraction rule** | The label-plus-next-text rule in (a), (b), and (d) matches hand-worked expected output on baseline, shuffled, and poisoned pages. | PASS ([`results/2026-11-30-test3`](results/2026-11-30-test3/report.md)) |
| **4. Shuffle keeps layout** | The same seed produces byte-identical pages, source order differs from baseline, and pixel difference from baseline is at most 1%. | Automated part PASS: 0 of 12 files differ, 8 of 8 item pages reordered, 0.000% pixels ([`results/2026-11-30-test4`](results/2026-11-30-test4/report.md)). By eye: 10 of 10 pairs alike on Nov 10 ([`results/2026-11-10-test4`](results/2026-11-10-test4/)); the rerun's `by-eye.md` is blank. |
| **5. Poisoning hides real values** | No real value appears in poisoned HTML. Every field shows its fake at 0 s and its real value at 3 s. | PASS ([`results/2026-11-30-test5`](results/2026-11-30-test5/report.md)) |
| **6. Honeypot and logging** | Trap requests log as hits for their run ID, normal requests do not, and a missing `User-Agent` logs as `unknown`. The tarpit part: scrapers obeying robots.txt never request `/maze/`. | PASS, tarpit part included ([`results/2026-11-30-test6`](results/2026-11-30-test6/report.md)) |
| **7. Failure handling** | Crawlers record 404s and timeouts, avoid link cycles, and stop at the page cap. (c) counts invalid model replies as failures without retrying. | PASS for (a)–(d) ([`results/2026-11-30-test7`](results/2026-11-30-test7/report.md)) and for (c) with a fake model ([`results/2026-11-30-test7-model`](results/2026-11-30-test7-model/report.md)) |
| **False positives** (added, D123) | A human-like visitor that clicks only visible links never hits the honeypot. | PASS: honeypot 0 of 20; tarpit 15 of 20, reported ([`results/2026-11-30-false-positive`](results/2026-11-30-false-positive/report.md)) |

The unit tests, which also pass:
- `npm test`: 30 tests, for the generator, the server and the defenses;
- `scoring/tests`: 36 tests;
- `measurement/tests`: 78 tests.

---

## Roadmap

### Milestone 1: Oct 21 – Nov 3 (test site and baseline scoring)
- [x] Data list (6 products × 10 fields, 2 articles × 5 fields)
- [x] Page generator (baseline condition)
- [x] Express server with request logger and `robots.txt`
- [x] Scraper output format and matching rules ([`docs/scraper-output.md`](docs/scraper-output.md))
- [x] Scoring script passes the hand-calculated Test 2
- [x] Scraper (a) scores at least 90% on baseline in each of 3 runs (70/70 in all three, Oct 30: [`results/2026-10-30-check2/`](results/2026-10-30-check2/))

**Milestone 1 completed Oct 30, four days early.**

### Milestone 2: Nov 4 – Nov 17
- [x] Scraper (b): written by Joseph; first baseline run 70/70 = 1.000, 0.036 s per page (Nov 6: [`results/2026-11-06-b-baseline/`](results/2026-11-06-b-baseline/))
- [x] DOM shuffling (Test 4 passed Nov 10: byte-identical regeneration, source order differs on all 8 item pages, 0.000% pixel difference, 10 pairs checked by eye; [`results/2026-11-10-test4/`](results/2026-11-10-test4/))
- [x] Honeypot link (Test 6 passed Nov 10: trap hit logged for the run, normal page not flagged, missing User-Agent logged as `unknown`; one hidden trap link per page, 0.000% pixel difference; [`results/2026-11-10-test6/`](results/2026-11-10-test6/))
- [x] Basic pixel-diff script (`measurement/screenshots.py` + `measurement/pixel_diff.mjs`; shuffled vs baseline: 0.000% on all 10 pages, Nov 9)
- [x] Baseline check for (a) and (b) (Test 3 passed Nov 11: (a) and (b) match the hand-worked output on the baseline and shuffled pages, [`results/2026-11-11-test3/`](results/2026-11-11-test3/); Test 1 passed Nov 11: 10 pages and 70 fields in each condition, (a) and (b) 70/70 in all 3 runs each, [`results/2026-11-11-test1/`](results/2026-11-11-test1/))

**Milestone 2 completed Nov 11, six days before Cut-line 1.**

### Milestone 3: Nov 18 – Dec 1
Re-planned Nov 16 after the scrum meeting: the LLM scraper (c), then the adaptive scraper (d), come next among the Ambitious work, and the metrics gain standard, comparable measures. See `SCHEDULE.md`.
- [x] Experiment runner (Nov 18: `measurement/run_experiment.py`) and results CSV (Nov 20: `scoring/results.py`, honeypot hits and page requests from the request log)
- [x] User-cost runner (pixel diff and SSIM, Lighthouse, axe-core, reading order). Done Nov 20 (`measurement/user_cost.py`): part 1 pixel diff, SSIM, reading order, HTML size; part 2 axe-core and Lighthouse
- [x] Standard metrics next to accuracy and fake-value rate (plan: `docs/metrics-plan.md`). Done Nov 20 in `scoring/results.py`: field-level precision, recall and F1, extraction success rate, relative reduction against baseline, honeypot detection and evasion rates. HTML size is in the user-cost runner (Nov 20), and the false-positive rate in `measurement/false_positive.py` (Nov 27, D123)
- [x] Essential runs: (a) and (b) on baseline, shuffled, and honeypot, 3 runs each (done Nov 18; planned Nov 23)
- [x] Test 7 for (a) and (b) (crawl part passed Nov 20; planned Nov 24). Fake-model part for (c): `measurement/test7_model.py` (Nov 27, D125); passes on the laptop (each bad answer in its own category, both runs finish; D127)
- [x] Honeypot false-positive check: `measurement/false_positive.py` (Nov 27, D123). Cloud run: honeypot 0 of 20 human-like visitors caught (0%); tarpit 15 of 20 (75%), because its entrance link is visible
- [x] Scraper (c) (Ollama, CPU, `llama3.2:3b`): baseline check passed Nov 18 (70/70 in all 3 runs; deadline Nov 22); runs on all three conditions done Nov 18 (planned Nov 28): shuffled 48–49/70, honeypot 70/70 with the trap visited
- [x] Scraper (d): written Nov 20 (Claude, at Joseph's request, D99). Baseline check and the runs on all three conditions done Nov 20 (9/9 runs, 70/70 everywhere, the trap never hit); Test 7 passes. Test 3 with (d) and a poisoned case passes 9/9 on the laptop (Nov 27, D124, D127)
- [x] Related-work table, published side, drafted from the papers (`docs/metrics-plan.md`); our side filled Nov 25 and Dec 3
- [x] Poisoning (Test 5), started Nov 23 because (c) and (d) finished early. The site and scoring side is ready (D105): the generator's `fakeValue` and `script` hooks, the real-values JSON, the fakes file, fakes in the results and Test 5. `site/defenses/poisoned.js` written Nov 23 (Claude, at Joseph's request, around his price case; D110). In the cloud it passes Test 5 (4/4), and a one-run preview gave (a) and (b) 70 fakes each and (d) 70/70 real values. Runs done Nov 23 on the laptop (commit `910ee22`, `results/2026-11-23-poisoned-2`; an earlier commit held the draft without the swap, and its runs don't count, D111): (a), (b) and (c) 0/70 with 70 fakes in every run, (d) 70/70 (D112). Test 5 passes on the laptop at the same commit (4/4; the swap at 2.0 s). Results over all 48 runs (`results/2026-11-23-results-all`; cross-check 707/707 agree): poisoning stops (a), (b) and (c) (recall 0%, a 100% drop, fake-value rate 100%) and has no effect on (d) (70/70, 4.65 s per page against 3.03 s). The user-cost runner now serves the pages, so poisoned pages swap, and reports how long the fakes stay on screen (2.02 s in the cloud check, D114). User cost on the laptop (`results/2026-11-23-user-cost-full-2`, D116): 0% pixel difference, SSIM 1.000, 0/70 fields out of order, 0 axe violations, no Lighthouse change beyond noise, HTML +17.5%, fakes on screen 2.0 s. Cross-check with it: 734/734 agree (D117)
- [x] Tarpit (If time permits), started Nov 23 at Joseph's choice, before the midterm's gate (D106). `site/defenses/tarpit.js` (Joseph, with some lines from Claude, D119); measurement side (D121). Done Nov 25 on the laptop (D122): Test 6 passes with its tarpit part (obeying (a), (b), (d): 0 maze requests; ignoring (a): 5); 9 runs ignoring robots.txt (`results/2026-11-25-tarpit`): (a), (b), (d) 70/70 in every run, 5 maze pages each, trapped 10.1, 10.2 and 22.2 s; user cost with all four defenses (`results/2026-11-25-user-cost-full`): tarpit 0.015% pixels (its visible link), HTML +1.6%, 0 axe. Results over 57 runs: `results/2026-11-25-results-all`; cross-check 942/942; comparison `results/2026-11-25-comparison`
- [x] Scraper (e): dropped at Cut-line 2 and reported as not done (D128): a vision model on the CPU-only laptop was too slow to fit before Dec 1; its parts of hypotheses 1 and 2 stay untested

### Milestone 4: Dec 2 – Dec 12
- [x] Remaining Ambitious runs: none left; all four defenses and (a)–(d) ran by Nov 25; (e) dropped (D128)
- [x] Final tables and figures for the report: the three measures (`measurement/compare.py`, D118); the report draft adds the accuracy grid, the protection-against-cost figure and the cell-by-cell check against the predictions (Dec 5, D132)
- [x] Related-work comparison and a scope-change section in the report (drafted Dec 5, D132: sections 2, 8 and 10)
- [x] Reproducibility manifest and final README: "Reproduce the results" (Nov 27, D129)
- [x] ⭐ Clean rerun from the README (Nov 30, D130): a fresh clone in `C:\dev` at commit `c335368`. Every check passes; the 57 runs match the originals run for run except (c) on shuffled (47, 48, 48 against 48, 49, 49; the same verdict); cross-check 936/936; user cost the same, with Lighthouse within ±30 ms (`results/rerun-*`, `results/2026-11-30-*`)
- [x] Supplementary check (Dec 7, D158, D164): scraper (c) on the tarpit, robots.txt ignored, 3 runs on the laptop at commit `6533dd7` (no code change since the rerun). 70/70 in every run; it entered the maze in 3 of 3 runs, 5 maze pages and 10.1 s each, like (a) and (b). Recount 856/856 with the rerun's runs (`results/2026-12-07-*`). Reported as a supplementary check; the 57-run grid stays the headline
- [x] Poster session in class on Dec 10 (the poster replaces the slide presentation). Poster drafted Dec 7 by Claude (D135), revised section by section, then finalized by the author: `poster/poster.pptx` and `poster/poster.pdf` are his final files (D165), printed at 36 × 48 in
- [x] Technical report (the handout: four headings, plus an appendix and references; PDF, LaTeX source and figures). Drafted Dec 5 (D132), rebuilt as LaTeX Dec 7 (D168), revised by the author with the poster-session feedback (D170, D173); final Dec 11: `report/main.tex` is the author's final text word for word, compiled to `report/main.pdf` (D174). The author kept the full version, which is longer than the handout's "about 2 pages"
- [x] Commit to grade tagged `final-submission` (Dec 11)
- [ ] Submit the report and the handout's links (poster PDF, editable poster, repository with the commit to grade) by Dec 12

**Cut-lines:** if (a), (b), shuffling, and the honeypot aren't working on Nov 17, no Ambitious work starts. Any Ambitious item that isn't running on Dec 1 is dropped and reported as not done.

The day-by-day plan is in [`SCHEDULE.md`](SCHEDULE.md).

---

## Scope and limitations

- **Excluded:** real or third-party websites, personal data, commercial AI agents, CAPTCHAs, rate limiting, IP blocking, fingerprinting, human screen-reader studies, and large-scale crawling.
- **Not generalized:** results describe this site, this local model, and these scrapers only.
- **Scope change (Nov 16, D66–D71):** after the scrum meeting, the LLM scraper (c) and the adaptive scraper (d) came before poisoning, scraper (e) and the tarpit, and the metrics gained standard, comparable measures. As it turned out, (c) and (d) finished early, so poisoning (D112) and the tarpit (D122) were both built and measured. Scraper (e) was dropped at Cut-line 2 (D128), which leaves its parts of hypotheses 1 and 2 untested.
- **One small, made-up site:** 10 pages and 70 fields. Real sites, with more pages, varied layouts and dynamic content, may behave differently.
- **One small local model:** Llama 3.2 3B on a CPU. Larger models were not tested.
- **Scrapers that knew nothing of the defenses:** real bots built to beat a specific defense would likely do better. Also, one project built both sides, and (d)'s 3 s wait was set to outlast the 2 s swap.
- **Three runs per cell, with no significance tests** (midterm §5). The false-positive check used a scripted visitor that clicks at random, not real people.
- **Comparability:** published studies use real sites, so raw scores are not directly comparable with this synthetic site. Comparisons are made through the same metric definitions and through relative effects (see [`docs/metrics-plan.md`](docs/metrics-plan.md)).
- **Fixed fakes:** each poisoned page carries one fixed set of fake values rather than new values per visit, so the results may overstate how well poisoning works against a scraper that fetches a page twice and compares.

## AI assistance

This project uses AI assistance (Claude). The test site and the measurement tooling were drafted with AI assistance; the setup of scraper (e) was also planned as AI-assisted, but (e) was dropped before it was built (D128). The shuffling and honeypot defenses, the tarpit route, and scrapers (a)–(c), including (c)'s prompt, parsing and failure rules, were written by the author. Scraper (d) was written by Claude at the author's request on Nov 20, a change from the midterm's plan; its first part already used lines Claude supplied (chat-keeper D98, D99). The poisoning defense (`site/defenses/poisoned.js`) was also written by Claude at the author's request, on Nov 23, around the author's own price case; this too is a change from the midterm's plan (D110). Some lines of the tarpit's maze function also came from Claude (D119). The final report was first drafted by Claude from this repository and the midterm, at the author's request (Dec 5, D132), then revised section by section and finalized by the author (D170, D173); Claude typeset the LaTeX source from his final text (D174). Its references come from the midterm and from papers the author read, not from AI. The class poster (`poster/`) was also first drafted by Claude at the author's request (Dec 7, D135–D162), and then revised and finalized by the author; the poster's own AI-use line lists the code Claude wrote, and this section and the chat-keeper record the rest. This README and the other project documents (`SCHEDULE.md`, `docs/`, `results/README.md`) were drafted and kept up to date by Claude and reviewed by the author. All AI-assisted code is reviewed, tested against the cases above, and explainable by the author.

Every prompt, question, and design decision made with AI assistance is logged in [`Claude-chat-keeper.md`](Claude-chat-keeper.md), with each decision checked against the midterm plan.

---

## References

1. K. Turk, S. Pastrana, and B. Collier, "A tight scrape: methodological approaches to cybercrime research data collection in adversarial environments." https://www.cl.cam.ac.uk/~bjc63/tight_scrape.pdf
2. R. Tatoris, H. Saxena, and L. Miglietti, "Trapping misbehaving bots in an AI Labyrinth," Cloudflare Blog, Mar. 19, 2025. https://blog.cloudflare.com/ai-labyrinth/
3. Ollama, "API." https://github.com/ollama/ollama/blob/main/docs/api.md
4. Express, "Hello world example," Express.js documentation (v5.x). https://expressjs.com/en/starter/hello-world.html
5. Playwright for Python, "Installation." https://playwright.dev/python/docs/intro
6. GoogleChrome, "Lighthouse." https://github.com/GoogleChrome/lighthouse
7. Deque Systems, "axe-core." https://github.com/dequelabs/axe-core
8. Mapbox, "pixelmatch." https://github.com/mapbox/pixelmatch
9. X. Li, T. Qiu, Y. Jin, L. Wang, H. Guo, X. Jia, X. Wang, and W. Dong, "WebCloak: Characterizing and Mitigating the Threats of LLM-Driven Web Agents as Intelligent Scrapers," IEEE S&P 2026. https://web-cloak.github.io/
10. A. Bhardwaj, N. Diwan, and G. Wang, "Beyond BeautifulSoup: Benchmarking LLM-Powered Web Scraping for Everyday Users," arXiv:2601.06301, 2026.
11. B. Y. Lin, Y. Sheng, N. Vo, and S. Tata, "FreeDOM: A Transferable Neural Architecture for Structured Information Extraction on Web Documents," KDD 2020.
12. R. Van Boxem, T. Barbette, C. Pelsser, and R. Sadre, "Shy Guys: A Light-Weight Approach to Detecting Robots on Websites," arXiv:2603.28546, 2026.
13. H. Venugopalan, S. Munir, S. Ahmed, T. Wang, S. T. King, and Z. Shafiq, "FP-Inconsistent: Measurement and Analysis of Fingerprint Inconsistencies in Evasive Bot Traffic," arXiv:2406.07647, 2025.
14. Z. Wang, A. C. Bovik, H. R. Sheikh, and E. P. Simoncelli, "Image Quality Assessment: From Error Visibility to Structural Similarity," IEEE Transactions on Image Processing, 13(4), 2004.
