'''
some custom color palettes 
and some that I picked off from places

Use as: 
```
    plt.rcParams["axes.prop_cycle"] = figkit.mdo_cycle
```
'''
from cycler import cycler

__all__ = [
    "vig_colors", "vig_list", "vig_cycle",
    "mist_list", "mist_cycle",
    "mdo_colors", "mdo_list", "mdo_cycle",
]

# My custom color palette
vig_colors = {
    'red'       : "#C20707",
    'blue'      : "#464EE5",
    'cyan'      : "#52B2B3",
    'orange'    : "#E68040",
    'violet'    : "#5401B3",
    'brown'     : "#542C1B",
    'pink'      : "#A8347F",
    'redpink'   : "#E3456A",
}

vig_list = list(vig_colors.values())
vig_cycle = cycler(color=vig_list)

# Categorical palette from Wadell et al. MIST paper
mist_list = [
    "#636EFA",
    "#EF553B",
    "#00CC96",
    "#AB63FA",
    "#FFA15A",
    "#19D3F3",
    "#FF6692",
    "#B6E880",
    "#FF97FF",
    "#FECB52",
]

mist_cycle = cycler(color=mist_list)

# Color palette inspired by Prof J Martin's MDO book
mdo_colors = {
    "blue"      : '#5878A3',   # (0.345, 0.471, 0.639)
    "red"       : '#D1535E',   # (0.820, 0.327, 0.369)
    "black"     : '#000000',
    "teal"      : '#49AC95',
    "amber"     : '#D8944D',
    "plum"      : '#6A3E74',
    "olive"     : '#485A25',
    "lblue"     : '#8FA8CC',
    'lred'      : '#F9B5C3',   # pale rose: faint on white, best for fills
}

mdo_list = list(mdo_colors.values())
mdo_cycle = cycler(color=mdo_list)



