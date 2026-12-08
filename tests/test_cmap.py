# test/test_cmap.py
import math
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.transforms import Bbox

import figkit  # noqa: F401  registers all fk.* colormaps
from figkit import style
from figkit.cmap_palette import sequential, diverging, cyclic, qualitative, spectral


style.use("mdoplain")

ncols = 5

groups = [
    ("Sequential", "bar", list(sequential)),
    ("Diverging", "bar", list(diverging)),
    ("Qualitative", "bar", list(qualitative)),
    ("Cyclic", "ring", list(cyclic)),
    ("Spectral", "hist", list(spectral)),
]

TITLE_SIZE = 12
GROUP_SIZE = 14
PAD_TOP_BOTTOM = 0.4  # inches, added above and below the whole figure


def storm_field(TH, RR, storms):
    X = RR * np.cos(TH)
    Y = RR * np.sin(TH)
    Z = np.zeros_like(RR)
    for cx, cy, amp, sig, k in storms:
        dx = X - cx
        dy = Y - cy
        rr = np.hypot(dx, dy)
        th = np.arctan2(dy, dx)
        envelope = amp * np.exp(-rr**2 / (2 * sig**2))
        curl = 1 + 0.35 * np.cos(k * th + 6 * rr)
        Z += envelope * curl
    Z += 0.15 * np.sin(3 * X) * np.cos(2 * Y + X)
    return Z


def smooth(y, sigma):
    half = int(3 * sigma)
    k = np.arange(-half, half + 1)
    kernel = np.exp(-k**2 / (2 * sigma**2))
    kernel /= kernel.sum()
    return np.convolve(y, kernel, mode="same")


storms = [
    (0.8, 0.4, 1.4, 0.45, 3),
    (-1.1, -0.6, 1.0, 0.55, 5),
    (-0.2, 1.3, -0.8, 0.35, 4),
    (1.5, -1.2, 0.7, 0.3, 6),
]

gradient = np.vstack([np.linspace(0, 1, 256)] * 2)

theta = np.linspace(0, 2 * np.pi, 361)
r = np.array([0.6, 1.0])
T, R = np.meshgrid(theta, r)

rr_grid = np.linspace(0, 2.5, 200)
th_grid = np.linspace(0, 2 * np.pi, 400)
TH, RR = np.meshgrid(th_grid, rr_grid)
Z_storm = storm_field(TH, RR, storms)
storm_values = Z_storm[np.isfinite(Z_storm)]

group_rows = []
for _, kind, keys in groups:
    if kind == "hist":
        group_rows.append(1)
    else:
        group_rows.append(math.ceil(len(keys) / ncols))

fig = plt.figure(
    figsize=(ncols * 2.8, sum(group_rows) * 2.4 + len(groups) * 0.7),
    layout="constrained",
)
subfigs = fig.subfigures(len(groups), 1, height_ratios=group_rows)

for sf, (label, kind, keys), nrows in zip(subfigs, groups, group_rows):
    sf.suptitle(label, fontsize=GROUP_SIZE, x=0.5, ha="center", fontweight="bold")

    if kind == "hist":
        axes = sf.subplots(1, len(keys), squeeze=False).ravel()
        norm = Normalize(storm_values.min(), storm_values.max())
        for ax, key in zip(axes, keys):
            name = f"fk.{key}"
            cm = plt.get_cmap(name)
            counts, edges = np.histogram(storm_values, bins=80)
            centres = 0.5 * (edges[:-1] + edges[1:])
            width = np.diff(edges)
            wavy = smooth(counts / counts.sum() * 100, sigma=5)
            ax.bar(
                centres,
                wavy,
                width=width,
                color=cm(norm(centres)),
                edgecolor="none",
            )
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            ax.set_xticks([])
            ax.set_yticks([])
            ax.set_title(name, fontsize=TITLE_SIZE)
        continue

    subplot_kw = {"projection": "polar"} if kind == "ring" else {}
    axes = sf.subplots(nrows, ncols, subplot_kw=subplot_kw, squeeze=False).ravel()

    for ax, key in zip(axes, keys):
        name = f"fk.{key}"
        if kind == "ring":
            ax.pcolormesh(T, R, T, cmap=name, vmin=0, vmax=2 * np.pi, shading="auto")
            ax.set_ylim(0, 1)
            ax.set_xticks([])
            ax.set_yticks([])
            ax.spines["polar"].set_visible(False)
        else:
            ax.imshow(gradient, aspect="auto", cmap=name)
            ax.set_axis_off()
        ax.set_title(name, fontsize=TITLE_SIZE)

    for ax in axes[len(keys):]:
        ax.set_axis_off()

out_dir = Path(__file__).resolve().parents[1] / "images"
out_dir.mkdir(exist_ok=True)
out_file = out_dir / "all_cmaps.pdf"

fig.canvas.draw()
renderer = fig.canvas.get_renderer()
tight = fig.get_tightbbox(renderer)
padded = Bbox.from_extents(
    tight.x0,
    tight.y0 - PAD_TOP_BOTTOM,
    tight.x1,
    tight.y1 + PAD_TOP_BOTTOM,
)

fig.savefig(out_file, dpi=300, bbox_inches=padded)
print(f"Saved {out_file}")

# plt.show()