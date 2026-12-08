'''
Colour cycles built automatically from the palettes.

Every palette in ``cmap_palette.qualitative`` gets a cycle in ``cycles``,
so adding a palette there is all it takes. Any other colormap (figkit's
own or matplotlib's) can be turned into a cycle by sampling it.

    import figkit
    figkit.use_cycle("mdo")            # set the default line colours
    figkit.use_cycle("fk.ocean", n=5)  # 5 colours sampled from a colormap
    ax.set_prop_cycle(figkit.cycle("vig"))  # one axes only
'''

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import colormaps
from matplotlib.colors import to_hex
from cycler import cycler

from .cmap_palette import qualitative

__all__ = ["cycles", "cycle", "use_cycle"]

# One cycle per qualitative palette, keyed by its name ("mdo", "vig", ...)
cycles = {name: cycler(color=colours) for name, colours in qualitative.items()}


def cycle(name, n=None):
    '''
    Return a colour cycler for a palette or colormap.

    Parameters
    ----------
    name : str
        A qualitative palette ("mdo"), or any registered colormap,
        with or without the "fk." prefix ("ocean", "fk.ocean", "viridis").
        Without the prefix, figkit's map is used if one exists.
    n : int, optional
        Number of colours. For a qualitative palette, the first ``n``
        colours (default: all of them). For a colormap, ``n`` evenly
        spaced samples (default: 6).
    '''
    key = name.removeprefix("fk.")
    if key in qualitative:
        return cycler(color=qualitative[key][:n])

    # figkit's own map wins over a matplotlib map of the same name ("ocean")
    for candidate in ("fk." + key, name):
        if candidate in colormaps:
            cmap = colormaps[candidate]
            break
    else:
        raise ValueError(f"figkit: no palette or colormap called {name!r}")

    n = 6 if n is None else n
    # A cyclic map ends where it starts: skip the repeated end colour
    endpoint = to_hex(cmap(0.0)) != to_hex(cmap(1.0))
    samples = np.linspace(0, 1, n, endpoint=endpoint)
    return cycler(color=[to_hex(cmap(s)) for s in samples])


def use_cycle(name, n=None):
    '''Make ``cycle(name, n)`` the default colour cycle for new axes.'''
    plt.rcParams["axes.prop_cycle"] = cycle(name, n)
