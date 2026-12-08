# tests/test_styles.py
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from figkit import style
from figkit.colors import mist_list
from figkit.plotter import axesplot, axescontour


import figkit  # noqa: F401  also registers cmc.* maps


out_dir = Path(__file__).resolve().parents[1] / "images/plotconfig"
out_dir.mkdir(exist_ok=True)

# x = np.pi*(1-np.cos(np.linspace(0, np.pi,23)))
t = np.linspace(-1, 1, 17)
k = 3.3                       # clustering strength: bigger k, tighter near the centre
x = np.pi*(1 + np.sinh(k*t)/np.sinh(k))

# Bean function (Martins & Ning, Engineering Design Optimization):
# a curved, bean-shaped valley with its minimum f = 0.0919 at (1.2134, 0.8241)
def bean(x1, x2):
    return (1 - x1)**2 + (1 - x2)**2 + 0.5*(2*x2 - x1**2)**2

X1, X2 = np.meshgrid(np.linspace(-2, 3, 300), np.linspace(-1, 3, 300))
Z = bean(X1, X2)
bean_levels = np.logspace(-1, 1.6, 10)   # log spacing shows the flat valley floor
bean_min = (1.2134, 0.8241)

linestyles_demo = ["-", "--", "-."]
symbs = ['s','o','d']

saved = []

def f(x,i):
    y =np.exp(-(np.pi-x)**2/(i+1))/np.sqrt(i+1)
    return y

for name in style.STYLES:
    plt.rcdefaults()
    style.use(name)

    fig, (ax0, ax1) = plt.subplots(1, 2, layout="constrained")

    for i in range(3):
        axesplot(x, f(x,i),
                 linestyle=linestyles_demo[i],
                 marker = symbs[i],
                 markerfacecolor ='none',
                 label=f"series {i + 1}",ax = ax0)

    ax0.set_xlabel(r"$x$")
    ax0.set_ylabel(r"$y$")
    ax0.set_title("Lines")
    ax0.legend()

    axescontour(X1, X2, Z, levels=bean_levels, ax=ax1)
    # axesplot(*bean_min, "*", color="#D1535E", markersize=10,
    #          label="minimum", ax=ax1)
    ax1.set_xlabel(r"$x_1$")
    ax1.set_ylabel(r"$x_2$")
    ax1.set_title("Bean function")

    out_file = out_dir / f"style_{name}.pdf"
    fig.savefig(out_file, dpi=300)
    plt.close(fig)
    saved.append(out_file)

for path in saved:
    print(f"Saved {path}")