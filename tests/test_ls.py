# tests/test_ls.py
'''
Draw every figkit linestyle as a table: name | sample line | code.

    python -m tests.test_ls
'''
from pathlib import Path

import matplotlib.pyplot as plt

from figkit.linestyles import linestyles

INK = "#222222"     # names and lines
MUTED = "#8A8A8A"   # codes and section headings


def plot_linestyles():
    items = list(linestyles.items())
    sections = [("Named", items[:4]), ("Parametrized", items[4:])]

    # One row per linestyle, plus a heading row and a gap per section
    rows = []
    for heading, styles in sections:
        if rows:
            rows.append(None)                 # gap between sections
        rows.append(heading)
        rows.extend(styles)

    fig, ax = plt.subplots(figsize=(6.5, 0.32 * len(rows) + 0.3))
    ax.set_xlim(0, 1)
    ax.set_ylim(len(rows) - 0.5, -0.5)        # first row at the top
    ax.set_axis_off()

    for y, row in enumerate(rows):
        if row is None:
            continue
        if isinstance(row, str):              # section heading
            ax.text(0.0, y, row.upper(), color=MUTED, fontsize=8,
                    fontweight="bold", va="center")
            continue
        name, style = row
        ax.text(0.0, y, name, color=INK, fontsize=10, va="center")
        ax.plot([0.22, 0.66], [y, y], linestyle=style, linewidth=1.5, color=INK)
        ax.text(0.70, y, repr(style), color=MUTED, fontsize=8.5,
                family="monospace", va="center")
    return fig


if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parents[1] / "images"
    out_dir.mkdir(exist_ok=True)
    fig = plot_linestyles()
    fig.savefig(out_dir / "linestyles.pdf", dpi=300, bbox_inches="tight")
    print(f"Saved {out_dir / 'linestyles.pdf'}")
