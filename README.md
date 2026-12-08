# figkit

Colormaps, colour cycles, linestyles and figure styles for scientific plots with matplotlib, plus plot helpers with clean arrowed axes.

![Jupiter-like planet drawn with fk.ember](docs/images/jupiter_ember.png)

**Documentation:** [vighnesh-jr.github.io/figkit](https://vighnesh-jr.github.io/figkit/) (or open [`docs/index.html`](docs/index.html) locally).

## Contents

- [Installation](#installation)
- [Quick start](#quick-start)
- [Styles](#styles)
- [Colour palettes and cycles](#colour-palettes-and-cycles)
- [Colormaps](#colormaps)
- [Plot helpers](#plot-helpers)
- [Linestyles](#linestyles)
- [Tests](#tests)
- [Docs](#docs)
- [Credits](#credits)

## Installation

figkit needs Python 3.9 or newer. pip installs its dependencies (matplotlib, numpy and cycler) automatically.

Straight from GitHub:

```bash
pip install git+https://github.com/Vighnesh-JR/figkit.git
```

To also get the extra colormaps from cmcrameri, cmocean and colorcet:

```bash
pip install "figkit[all] @ git+https://github.com/Vighnesh-JR/figkit.git"
```

To work on figkit itself, clone it and install in editable mode, so your changes take effect without reinstalling:

```bash
git clone https://github.com/Vighnesh-JR/figkit.git
cd figkit
pip install -e ".[all]"
```

## Quick start

```python
import numpy as np
import matplotlib.pyplot as plt
import figkit

figkit.style.use("mdoplain")          # fonts, sizes, axes colour and the MDO colour cycle

x = np.linspace(0, 10, 200)
fig, ax = plt.subplots()
figkit.axesplot(x, np.sin(x), ax=ax)  # like ax.plot, with arrowed axes
plt.show()
```

## Styles

| Name | Use |
|---|---|
| `mdoplain` | The default. Serif text, grey axes and the MDO colour cycle |
| `paper` | Smaller serif text and the MIST colour cycle, for journal figures |
| `slides` | Sans-serif, larger text and thicker lines for presentations |

```python
figkit.style.use("paper")
```

![The mdoplain style](docs/images/style_mdoplain.png)

The axes colour of `mdoplain` is set by `c` in `figkit/style.py`. The serif styles ask for Times New Roman, which pip can't install; matplotlib falls back to DejaVu Serif when it is missing.

## Colour palettes and cycles

| Palette | Names | Notes |
|---|---|---|
| MDO | `mdo_colors`, `mdo_list`, `mdo_cycle` | Muted theme; its first six colours stay distinct for colour-blind readers |
| Vig | `vig_colors`, `vig_list`, `vig_cycle` | Bright custom palette |
| MIST | `mist_list`, `mist_cycle` | From the MIST paper (Wadell et al.) |

Every qualitative palette also gets a colour cycle automatically, and any colormap can be sampled into one:

```python
figkit.use_cycle("mdo")                  # default colours for new plots
figkit.use_cycle("mdo", n=4)             # first 4 colours only
figkit.use_cycle("ocean", n=5)           # 5 colours sampled from a colormap
ax.set_prop_cycle(figkit.cycle("vig"))   # one axes only
figkit.cycles                            # all the automatic cycles
```

![The MDO colour cycle](docs/images/cycle_mdo.png)

## Colormaps

Every colormap is registered under the `fk.` prefix, with a reversed version ending in `_r`.

```python
plt.imshow(data, cmap="fk.ember")
plt.imshow(data, cmap="fk.ember_r")
```

| Group | Colormaps |
|---|---|
| Sequential | `ember`, `ocean`, `bluepurple`, `monsoon`, `budapest` |
| Diverging | `fluid`, `rdwtbl`, `madmax` |
| Spectral | `storm`, `terrain`, `radar`, `watervapor` |
| Cyclic | `gbhcyc`, `br2049cyc`, `tron`, `annihilation`, `solaris`, `underskin`, `exmachina` |
| Qualitative | `vig`, `mist`, `mdo`, `rbgy`, `gbhql` |

With the `[all]` extras installed, the cmcrameri, cmocean and colorcet maps are aliased too: `cmc.batlow` → `fk.batlow`, `cmo.thermal` → `fk.thermal`, `cet_fire` → `fk.fire`. `figkit.cmaps.missing` lists any of those packages that aren't installed.

To add a palette, put a list of hex colours under a name in the right dictionary in `figkit/cmap_palette.py`. It's registered as `fk.<name>` the next time figkit is imported, and a qualitative one also gets a colour cycle.

## Plot helpers

| Function | Does |
|---|---|
| `axesplot(*args, ax=None, nbins=4, arrowsize=20, **kwargs)` | `ax.plot` with no top/right spines, arrowheads on the axes and about 4 ticks per axis |
| `axescontour(*args, ax=None, nbins=4, arrowsize=20, colors="#5878A3", linewidths=1.2, **kwargs)` | `ax.contour` with the same axes look |
| `plottriangle(x1, x2, x3, fill=False, fillcolor="k", ax=None, **kwargs)` | Draws a triangle from its corners, optionally filled |

```python
figkit.axescontour(X1, X2, Z, levels=np.logspace(-1, 1.6, 12))
figkit.axesplot(1.21, 0.82, "*", color="#D1535E", markersize=12)
```

![axescontour on the bean function](docs/images/axescontour.png)

The arrowheads take the axis colour from the active style. Both helpers can be mixed on the same axes; the arrows are drawn once.

## Linestyles

```python
from figkit import linestyles

ax.plot(x, y, linestyle=linestyles["dash_dense"])
```

![figkit linestyles](docs/images/linestyles.png)

## Tests

The test scripts draw each palette, style and plotter, and save the figures to `images/`. Run them from the project root:

```bash
python -m tests.test_cmap      # images/all_cmaps.pdf
python -m tests.test_ls        # images/linestyles.pdf
python -m tests.test_styles    # images/plotconfig/
python -m tests.planet_test    # Jupiter-like globes, images/planets/
```

## Docs

The HTML documentation lives in `docs/`. After changing palettes, styles or plotters, rebuild its figures and data:

```bash
python docs/make_figures.py
```

To host it on GitHub Pages: push the repository to GitHub, then in the repository's **Settings → Pages**, choose **Deploy from a branch**, pick your main branch and the `/docs` folder.

## Credits

- Crameri, F. (2020), Scientific colour maps. Colormaps in `cmcrameri` are MIT licensed. Cite Crameri, Shephard and Heron (2020), *Nature Communications* 11, 5444.
- Thyng, K. M. et al. (2016), "True colors of oceanography", *Oceanography* 29(3). Colormaps in `cmocean` are MIT licensed.
- Kovesi, P. (2015), "Good Colour Maps: How to Design Them", arXiv:1509.03700. Colormaps in `colorcet` are CC-BY licensed.
- Okabe, M. and Ito, K., Color Universal Design.
- Paul Tol's colour schemes (SRON technical note).
- Bean function: Martins, J. R. R. A. and Ning, A. (2021), *Engineering Design Optimization*, Cambridge University Press.

## License

MIT. See [LICENSE](LICENSE).

Created by Vighnesh JR.
