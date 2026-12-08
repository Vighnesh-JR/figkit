# tests/planet_test.py
'''
Jupiter-like planet: zonal belts and zones with turbulent edges, a Great
Red Spot style oval and a row of white ovals that swirl the bands around
them. Each colormap is drawn on the globe next to its value histogram, and
the spot is also drawn as a contour map. Figures go to images/planets/.

    python -m tests.planet_test
'''
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize

import figkit  # noqa: F401  registers fk.* colormaps
from figkit.plotter import axescontour


# -- the planet ----------------------------------------------------------------

# (lat0, lon0, half-width in lon, half-height in lat, strength, twist)
# strength > 0: bright oval; < 0: dark oval. twist: how far bands wrap round it
SPOTS = [
    (-0.38,  0.25, 0.24, 0.11, -1.2,  2.4),   # Great Red Spot style oval
    (-0.60, -0.55, 0.07, 0.05,  1.1,  2.0),   # white ovals
    (-0.60, -0.15, 0.06, 0.045, 1.0,  2.0),
    (-0.62,  0.85, 0.06, 0.045, 1.0,  2.0),
    ( 0.30, -0.70, 0.11, 0.045, -0.9, -2.0),  # brown barge (north)
]


def _wrap(a):
    return (a + np.pi) % (2*np.pi) - np.pi


def bands(lat, lon):
    '''Belts and zones: alternating stripes with wavy, turbulent edges.'''
    # festoons and waves along the band edges
    lat = (lat + 0.035*np.sin(6*lon + 5*lat)
               + 0.018*np.sin(17*lon - 11*lat)
               + 0.008*np.sin(41*lon + 23*lat))
    z = (np.cos(9*lat + 0.6*np.sin(3*lat))          # main belts and zones
         + 0.45*np.cos(19*lat + 1.0)                # thinner stripes
         + 0.20*np.cos(37*lat + 0.4*np.sin(5*lon))) # fine streaks
    return z * np.cos(lat)**0.6                     # bands fade towards the poles


def swirl(lat, lon, spots):
    '''Wrap the band pattern round each oval, like flow round a vortex.'''
    for lat0, lon0, a, b, _, twist in spots:
        x = _wrap(lon - lon0) * np.cos(lat0) / a
        y = (lat - lat0) / b
        r2 = x**2 + y**2
        ang = twist * np.exp(-r2 / 1.2)            # swirl stays close to the oval
        c, s = np.cos(ang), np.sin(ang)
        x, y = c*x - s*y, s*x + c*y
        lat = lat0 + y*b
        lon = lon0 + x*a/np.cos(lat0)
    return lat, lon


def jupiter_field(lat, lon, spots=SPOTS):
    lat_s, lon_s = swirl(lat, lon, spots)
    Z = bands(lat_s, lon_s)
    for lat0, lon0, a, b, amp, _ in spots:
        x = _wrap(lon - lon0) * np.cos(lat0) / a
        y = (lat - lat0) / b
        r2 = x**2 + y**2
        Z += amp * np.exp(-r2**3)                   # flat-topped oval body
        Z += 0.5*abs(amp) * np.exp(-((np.sqrt(r2) - 1.1)/0.18)**2)  # bright rim
    return Z


# -- plots ---------------------------------------------------------------------

def globe_grid(n=600):
    x = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(x, x)
    rho2 = X**2 + Y**2
    mask = rho2 <= 1
    Zs = np.sqrt(np.clip(1 - rho2, 0, None))
    lat = np.arcsin(np.clip(Y, -1, 1))
    lon = np.arctan2(X, Zs)
    return lat, lon, mask


def plot_planet_globe(cmap, n=700, lon_shift=0.0, title=None, bins=80):
    lat, lon, mask = globe_grid(n)

    Z = np.full(lat.shape, np.nan)
    Z[mask] = jupiter_field(lat[mask], lon[mask] + lon_shift)

    cm = plt.get_cmap(cmap).copy()
    cm.set_bad("white")
    norm = Normalize(np.nanmin(Z), np.nanmax(Z))

    fig, (ax_globe, ax_hist) = plt.subplots(
        1, 2,
        figsize=(11, 5),
        gridspec_kw={"width_ratios": [1, 1.2]},
        layout="constrained",
    )

    # origin="lower" puts north at the top
    ax_globe.imshow(np.ma.masked_invalid(Z), cmap=cm, norm=norm, origin="lower")
    ax_globe.set_axis_off()
    ax_globe.set_title(title or cmap)

    counts, edges = np.histogram(Z[mask], bins=bins)
    centres = 0.5 * (edges[:-1] + edges[1:])
    ax_hist.bar(
        centres,
        counts / counts.sum() * 100,
        width=np.diff(edges),
        color=cm(norm(centres)),
        edgecolor="none",
    )
    ax_hist.set_xlabel("field value")
    ax_hist.set_ylabel("% of globe")

    sm = plt.cm.ScalarMappable(norm=norm, cmap=cm)
    fig.colorbar(sm, ax=ax_hist, orientation="horizontal", pad=0.15)

    return fig


def plot_spot_contour(n=700, levels=12):
    '''Contour map of the bands round the Great Red Spot style oval.'''
    lat0, lon0 = SPOTS[0][:2]
    lon = np.linspace(lon0 - 0.75, lon0 + 0.75, n)
    lat = np.linspace(lat0 - 0.36, lat0 + 0.36, n // 2)
    LON, LAT = np.meshgrid(lon, lat)
    Z = jupiter_field(LAT, LON)
    with plt.rc_context(figkit.style.STYLES["mdoplain"]):
        fig, ax = plt.subplots(figsize=(8, 4.2), layout="constrained")
        axescontour(np.degrees(LON), np.degrees(LAT), Z, levels=levels,
                    linestyles="solid", ax=ax)
        ax.set_aspect("equal")
        ax.set_xlabel(r"longitude ($^\circ$)")
        ax.set_ylabel(r"latitude ($^\circ$)")
        ax.set_title("Great spot")
    return fig


if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parents[1] / "images" / "planets"
    out_dir.mkdir(parents=True, exist_ok=True)

    for name in ["fk.ember", "fk.budapest", "fk.storm_r", "fk.terrain"]:
        fig = plot_planet_globe(name, title=name)
        out_file = out_dir / f"jupiter_{name.replace('.', '_')}.pdf"
        fig.savefig(out_file, dpi=300)
        plt.close(fig)
        print(f"Saved {out_file}")

    fig = plot_spot_contour()
    out_file = out_dir / "jupiter_spot_contour.pdf"
    fig.savefig(out_file, dpi=300)
    plt.close(fig)
    print(f"Saved {out_file}")
