# Technical report

The final technical report, organized under the four headings the course's final-project handout requires: What I built, How my code works, How I know it works, and What I learned. It is about 2 pages, plus references and a short appendix.

| File | What it is |
|---|---|
| `main.tex` | The LaTeX source |
| `figures/architecture.pdf` | Fig. 1, the midterm's architecture diagram updated to the system as built |
| `figures/make_architecture.py` | Redraws Fig. 1: `python report/figures/make_architecture.py` |
| `main.pdf` | The compiled report (draft until the author sets `\draftfalse`) |

**Build:** from this folder, run `pdflatex main.tex` twice. It uses only standard packages (the TeX Live "recommended" set), so it also compiles on Overleaf: upload `main.tex` and the `figures/` folder.

**Draft notes:** the yellow boxes show while `\drafttrue` is set near the top of `main.tex`. Set it to `\draftfalse` before submitting.

The text was first drafted by Claude at the author's request (chat-keeper D132, D168) and is revised by the author.
