# cmaps

import importlib

from matplotlib import colormaps
from matplotlib.colors import LinearSegmentedColormap, ListedColormap

from .cmap_palette import sequential, diverging, cyclic, qualitative, spectral


def _register(cmap, name):
    colormaps.register(cmap, name=name, force=True)
    colormaps.register(cmap.reversed(), name=name + "_r", force=True)


def _alias_prefix(prefix):
    for source in list(colormaps):
        if source.endswith("_r"):
            continue
        if not source.startswith(prefix):
            continue
        name = "fk." + source[len(prefix):]
        if name in colormaps:
            continue
        _register(colormaps[source].copy(), name)


# 1. Optional third-party packages: alias every map under the fk. prefix.
#    They come with `pip install "figkit[all]"`. A missing one is skipped
#    quietly and listed in `figkit.cmaps.missing`.
missing = []
for module, prefix in [("cmcrameri", "cmc."), ("cmocean", "cmo."), ("colorcet", "cet_")]:
    try:
        importlib.import_module(module)
    except ImportError:
        missing.append(module)
        continue
    _alias_prefix(prefix)


# 2. Your own palettes (registered last, so they win any name clash)
for key, stops in sequential.items():
    _register(LinearSegmentedColormap.from_list(f"fk.{key}", stops), f"fk.{key}")

for key, stops in diverging.items():
    _register(LinearSegmentedColormap.from_list(f"fk.{key}", stops), f"fk.{key}")

for key, stops in cyclic.items():
    _register(LinearSegmentedColormap.from_list(f"fk.{key}", stops), f"fk.{key}")

for key, stops in spectral.items():
    _register(LinearSegmentedColormap.from_list(f"fk.{key}", stops), f"fk.{key}")

for key, colours in qualitative.items():
    _register(ListedColormap(colours, name=f"fk.{key}"), f"fk.{key}")