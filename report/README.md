# Technical report

The final technical report, organized under the four headings the course's final-project handout requires: What I built, How my code works, How I know it works, and What I learned. The body is 2 pages (title through section 4), followed by the references and an appendix (the full tests table, the poster-session feedback with how the work relates to the references, and the commands that reproduce the main results).

| File | What it is |
|---|---|
| `main.tex` | The LaTeX source |
| `figures/architecture.pdf` | Fig. 1, the midterm's architecture diagram updated to the system as built |
| `figures/make_architecture.py` | Redraws Fig. 1: `python report/figures/make_architecture.py` |
| `main.pdf` | The compiled report, as submitted |

**Build:** from this folder, run `pdflatex main.tex` twice. It uses only standard packages (the TeX Live "recommended" set), so it also compiles on Overleaf: upload `main.tex` and the `figures/` folder.

The text was drafted with Claude at the author's request and revised by the author through the section-by-section review (chat-keeper D132, D168, D170, D173); the report's "How did you use LLMs?" paragraph discloses this.
