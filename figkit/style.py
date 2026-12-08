'''
Plotting style configs
'''

import matplotlib.pyplot as plt
from .colors import mdo_cycle,mist_cycle

BASE_PAPER = {
    # Font
    'font.family': 'serif',
    'font.serif': ['Times New Roman', 'Times', 'DejaVu Serif'],
    'mathtext.fontset': 'stix',
    'axes.prop_cycle' : mist_cycle,

    # Font sizes (9 pt labels to match the figure size in print)
    'font.size': 12,
    'axes.labelsize': 12,
    'axes.titlesize': 12,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10,

    # Axes
    'axes.linewidth': 0.8,
    'xtick.major.width': 0.6,
    'ytick.major.width': 0.6,
    'xtick.minor.width': 0.4,
    'ytick.minor.width': 0.4,

    # Ticks
    'xtick.direction': 'out',
    'ytick.direction': 'out',
    'xtick.top': False,
    'ytick.right': False,

    # Lines
    'lines.linewidth': 1.0,

    # Legend
    'legend.frameon': False,
    # Figure
    'figure.figsize': (8, 4),

    # Save
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
}

# Colour of the axes, ticks and labels in the MDO style: set it here
c = "#77706E"   # RGB (0.467, 0.439, 0.431)

MDO = {
    'font.family': 'serif',
    'mathtext.fontset': 'stix',
    "axes.prop_cycle" : mdo_cycle,

    # Axes colour
    'axes.edgecolor': c,     # spines
    'xtick.color': c,        # tick marks and tick labels
    'ytick.color': c,
    'axes.labelcolor': c,    # xlabel / ylabel
    'axes.titlecolor': c,    # title
    'text.color': c,         # legend text, annotations, other text

    # Font size
    'font.size': 12,
    'axes.labelsize': 17,
    'xtick.labelsize': 12,
    'ytick.labelsize': 12,
    'legend.fontsize': 10,

    # Ticks
    'xtick.direction': 'inout',
    'ytick.direction': 'inout',
    # Legend
    'legend.frameon': False,

    # Figure
    'figure.figsize': (8, 4),

    # Save
    'savefig.dpi': 300,
    'savefig.bbox': 'tight'
}

SLIDES = {
    # Font
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
    'mathtext.fontset': 'dejavusans',
    'axes.prop_cycle' : mist_cycle,

    # Font sizes (larger for projection)
    'font.size': 16,
    'axes.labelsize': 20,
    'axes.titlesize': 22,
    'xtick.labelsize': 16,
    'ytick.labelsize': 16,
    'legend.fontsize': 14,

    # Axes
    'axes.linewidth': 1.5,
    'xtick.major.width': 1.5,
    'ytick.major.width': 1.5,
    'xtick.minor.width': 1.0,
    'ytick.minor.width': 1.0,

    # Ticks
    'xtick.direction': 'out',
    'ytick.direction': 'out',
    'xtick.top': False,
    'ytick.right': False,

    # Lines
    'lines.linewidth': 2.5,

    # Legend
    'legend.frameon': False,

    # Figure
    'figure.figsize': (10, 5.6),

    # Save
    'savefig.bbox': 'tight',
}



STYLES = {
    'slides': SLIDES,
    'mdoplain': MDO,
    'paper' :BASE_PAPER
}

def use(name='mdoplain'):
    plt.rcParams.update(STYLES[name])

