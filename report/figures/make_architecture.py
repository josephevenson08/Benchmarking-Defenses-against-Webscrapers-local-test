"""Fig. 1 of the report: the midterm's architecture diagram, updated to the system as built.

Run from the repository root: python report/figures/make_architecture.py
Writes report/figures/architecture.pdf (for LaTeX) and architecture.png (for checking by eye).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parent
BLUE, BLUE_FILL = "#1f4e9c", "#eef3fa"      # in the midterm's design
ORANGE, ORANGE_FILL = "#c47a00", "#fff4e0"  # added after the midterm
GREY = "#8a8a8a"                            # planned, then dropped

fig, ax = plt.subplots(figsize=(7.0, 2.45))
ax.set_xlim(0, 7.0)
ax.set_ylim(0, 2.45)
ax.axis("off")


def box(x, y, w, h, title, lines, kind="midterm"):
    edge, fill, style = {"midterm": (BLUE, BLUE_FILL, "-"), "new": (ORANGE, ORANGE_FILL, "-"),
                         "dropped": (GREY, "white", "--")}[kind]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                linewidth=1.1, edgecolor=edge, facecolor=fill, linestyle=style))
    if not lines:  # a one-line box: the title, centred
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center", fontsize=5.8,
                color=GREY if kind == "dropped" else "black")
        return
    ax.text(x + w / 2, y + h - 0.07, title, ha="center", va="top", fontsize=7.0, fontweight="bold")
    for i, line in enumerate(lines):  # file names in monospace, words in the normal font
        code = any(mark in line for mark in ("/", ".py", ".js", ".json"))
        ax.text(x + w / 2, y + h - 0.25 - i * 0.135, line, ha="center", va="top",
                fontsize=5.6 if code else 6.0, family="monospace" if code else "sans-serif", color="#333333")


def arrow(x1, y1, x2, y2, text=None, both=False, dx=0.0, dy=0.06):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="<|-|>" if both else "-|>",
                                 mutation_scale=8, linewidth=0.9, color="#444444"))
    if text:
        ax.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, text, ha="center", va="bottom", fontsize=5.6,
                color="#444444", bbox=dict(facecolor="white", edgecolor="none", pad=0.6))


H = 0.72
TOP, BOT = 1.38, 0.30
# Top row: building and serving the sites, and the scrapers
box(0.02, TOP, 1.12, H, "Data list", ["data/items.json", "70 values:", "site + answer key"])
box(1.36, TOP, 1.30, H, "Page generator", ["site/generate.js", "+ 4 defenses in", "site/defenses/"])
box(2.88, TOP, 1.12, H, "5 site versions", ["conditions/<site>/", "10 pages,", "robots.txt"])
box(4.22, TOP, 1.30, H, "Express server", ["site/server.js", "request logger,", "/trap, /maze/*"])
box(5.80, TOP, 1.18, H, "Scrapers (a)-(d)", ["scrapers/*.py", "Playwright;", "Ollama for (c)"])
box(5.80, 2.17, 1.18, 0.22, "(e) vision: dropped", [], kind="dropped")
arrow(1.14, TOP + H / 2, 1.36, TOP + H / 2)
arrow(2.66, TOP + H / 2, 2.88, TOP + H / 2)
arrow(4.00, TOP + H / 2, 4.22, TOP + H / 2)
arrow(5.52, TOP + H / 2, 5.80, TOP + H / 2, text="HTTP", both=True, dy=0.13)

# Bottom row: measuring, scoring and checking
box(5.80, BOT, 1.18, H, "Raw results", ["results/<run>/", "outputs, logs,", "manifest.json"])
box(4.22, BOT, 1.30, H, "Scoring", ["scoring/score.py", "scoring/results.py", "vs. the answer key"])
box(2.88, BOT, 1.12, H, "Tables, figures", ["measurement/", "compare.py"], kind="new")
box(1.36, BOT, 1.30, H, "Cost to visitors", ["user_cost.py", "Lighthouse, axe-core,", "SSIM, reading order"])
box(0.02, BOT, 1.12, H, "Checks", ["recount and", "simulated visitors", "measurement/*.py"], kind="new")
arrow(6.39, TOP, 6.39, BOT + H, text="3 runs per cell", dx=0.0, dy=-0.06)
arrow(4.87, TOP, 5.80, BOT + H - 0.12, text="request log", dx=-0.33, dy=-0.06)
arrow(5.80, BOT + H / 2, 5.52, BOT + H / 2)
arrow(4.22, BOT + H / 2, 4.00, BOT + H / 2)
arrow(2.66, BOT + H / 2, 2.88, BOT + H / 2)
arrow(0.58, TOP, 0.58, BOT + H, text="recount", dx=0.22, dy=-0.05)

# Legend
for i, (kind, label) in enumerate((("midterm", "in the midterm's design"), ("new", "added after the midterm"),
                                   ("dropped", "planned, then dropped"))):
    edge, fill, style = {"midterm": (BLUE, BLUE_FILL, "-"), "new": (ORANGE, ORANGE_FILL, "-"),
                         "dropped": (GREY, "white", "--")}[kind]
    x = 0.05 + i * 1.75
    ax.add_patch(FancyBboxPatch((x, 0.03), 0.22, 0.13, boxstyle="round,pad=0.01,rounding_size=0.03",
                                linewidth=1.0, edgecolor=edge, facecolor=fill, linestyle=style))
    ax.text(x + 0.30, 0.095, label, va="center", fontsize=6.2, color="#333333")

fig.savefig(OUT / "architecture.pdf", bbox_inches="tight", pad_inches=0.02)
fig.savefig(OUT / "architecture.png", dpi=200, bbox_inches="tight", pad_inches=0.02)
print("wrote", OUT / "architecture.pdf")
