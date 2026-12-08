'''
figkit
---

Created by `Vighnesh JR`

It is a plotting library with new colormaps
and linestyles and also some custom plotting styles
that were inspired by prof J Martin's MDO book

it is a wrapper based on python's `matplotlib` library
'''

__version__ = "0.1.0"

from . import cmaps  # noqa: F401  registers the custom colormaps
from . import colors
from .colors import *  # noqa: F401,F403  everything in colors.__all__
from .linestyles import linestyles
from .cycles import cycles, cycle, use_cycle
from . import style
from .plotter import * # all custom plots 

__all__ = [
    "style",
    "cycles",
    "cycle",
    "use_cycle",
    "linestyles",
    *colors.__all__,
    *plotter.__all__,
]