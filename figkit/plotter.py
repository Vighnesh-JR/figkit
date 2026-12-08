'''
Custom plotting helpers built on matplotlib.
'''

import matplotlib.pyplot as plt
from matplotlib.path import Path


__all__ = ["plottriangle", "axesplot", "axescontour"]


# Stealth arrowheads (triangle with a notched back). The marker's origin,
# which lands on the end of the axis line, sits inside the solid part of the
# arrow (between the notch at -0.22 and the tip at +0.5), so the arrowhead
# covers the end of the spine and nothing pokes out past the tip.
_STEALTH_UP = Path([(0, 0.5), (0.4, -0.5), (0, -0.22), (-0.4, -0.5), (0, 0.5)],
                   [Path.MOVETO, Path.LINETO, Path.LINETO, Path.LINETO,
                    Path.CLOSEPOLY])
_STEALTH_RIGHT = Path([(0.5, 0), (-0.5, 0.4), (-0.22, 0), (-0.5, -0.4), (0.5, 0)],
                      _STEALTH_UP.codes)


def plottriangle(x1, x2, x3, fill=False, fillcolor="k", ax=None, **kwargs):
    '''
    Plot a triangle from its three corners.

    Parameters
    ----------
    x1, x2, x3 : (x, y) pairs
        The corners of the triangle.
    fill : bool, optional
        If True, fill the triangle with ``fillcolor``.
    fillcolor : color, optional
        Fill colour, used only when ``fill`` is True.
    ax : matplotlib.axes.Axes, optional
        Axes to draw on. Defaults to the current axes.
    **kwargs
        Passed to ``ax.plot`` for the outline.

    Returns
    -------
    list of Line2D
        The outline, drawn as one closed line.
    '''
    if ax is None:
        ax = plt.gca()

    xs = [x1[0], x2[0], x3[0], x1[0]]
    ys = [x1[1], x2[1], x3[1], x1[1]]

    if fill:
        ax.fill(xs, ys, color=fillcolor, label="_nolegend_")
    return ax.plot(xs, ys, **kwargs)


def axesplot(*args, ax=None, nbins=4, arrowsize=20, **kwargs):
    '''
    Same as `plt.plot`, but with no top/right spines and arrows on the axes.

    The axes are styled only once, so calling this several times on the
    same axes is fine.

    Parameters
    ----------
    ax : matplotlib.axes.Axes, optional
        Axes to draw on. Defaults to the current axes.
    nbins : int or None, optional
        Maximum number of tick intervals on each axis (default 4).
        Matplotlib still picks round numbers, so there may be fewer.
        Pass None to keep matplotlib's automatic ticks.
    arrowsize : float, optional
        Size of the arrowheads, as a marker size in points (default 20).
        Used only on the first call for an axes.

    Returns
    -------
    list of Line2D
        The lines returned by ``ax.plot``.
    '''

    if ax is None:
        ax = plt.gca()
    lines = ax.plot(*args, **kwargs)
    _style_axes(ax, nbins, arrowsize)
    return lines


def axescontour(*args, ax=None, nbins=4, arrowsize=20,
                colors="#5878A3", linewidths=1.2, **kwargs):
    '''
    Same as `plt.contour`, with the axes styled like `axesplot`.

    Parameters
    ----------
    *args
        As for ``plt.contour``: ``Z``, or ``X, Y, Z``, then optionally
        ``levels``.
    ax : matplotlib.axes.Axes, optional
        Axes to draw on. Defaults to the current axes.
    nbins : int or None, optional
        Maximum number of tick intervals on each axis (default 4).
    arrowsize : float, optional
        Size of the arrowheads (default 20). Used only on the first call
        for an axes.
    colors : color or list of colors, optional
        Contour line colour (default the MDO blue, ``#5878A3``).
        Pass ``colors=None, cmap=...`` to colour the levels by a colormap.
    linewidths : float, optional
        Contour line width (default 1.2).
    **kwargs
        Passed to ``ax.contour`` (``levels``, ``alpha``, ``linestyles``...).

    Returns
    -------
    QuadContourSet
        The contour set from ``ax.contour``, e.g. for ``ax.clabel``.
    '''
    if ax is None:
        ax = plt.gca()
    cs = ax.contour(*args, colors=colors, linewidths=linewidths, **kwargs)
    _style_axes(ax, nbins, arrowsize)
    return cs


def _style_axes(ax, nbins, arrowsize):
    '''Shared axes look: tick count, no top/right spines, stealth arrows.'''
    if nbins is not None:
        ax.locator_params(nbins=nbins)

    if getattr(ax, "_figkit_styled", False):
        return
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    # Arrowheads match the axis lines (axes.edgecolor in the style) and
    # are drawn above the spines (zorder 2.5) so they hide the line end.
    # The marker path spans 1 unit, so halve arrowsize to keep its scale.
    arrow = dict(transform=ax.transAxes, clip_on=False,
                 markersize=arrowsize / 2, markeredgewidth=0, zorder=3,
                 color=ax.spines["left"].get_edgecolor(),
                 label="_nolegend_")
    ax.plot(1, 0, marker=_STEALTH_RIGHT, **arrow)
    ax.plot(0, 1, marker=_STEALTH_UP, **arrow)
    ax._figkit_styled = True
