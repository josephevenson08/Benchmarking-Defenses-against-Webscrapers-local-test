# Technical report

The final technical report, organized under the four headings the course's final-project handout requires: What I built, How my code works, How I know it works, and What I learned. It is the LaTeX version of the author's final Word report (Dec 11), with the same text: about 5 pages for the title block and the four sections, then the references and an appendix (the full tests table, how the results relate to the references, and the commands that reproduce the main results). The 2-page version is in the git history (commit 90b52dd).

| File | What it is |
|---|---|
| `main.tex` | The LaTeX source |
| `figures/architecture.pdf` | Fig. 1, the midterm's architecture diagram updated to the system as built |
| `figures/make_architecture.py` | Redraws Fig. 1: `python report/figures/make_architecture.py` |
| `main.pdf` | The compiled report, as submitted |

**Build:** from this folder, run `pdflatex main.tex` twice. It uses only standard packages (the TeX Live "recommended" set), so it also compiles on Overleaf: upload `main.tex` and the `figures/` folder.

The text was drafted with Claude at the author's request and revised by the author through the section-by-section review (chat-keeper D132, D168, D170, D173, D174); the report's "How did you use LLMs?" paragraph discloses this.
