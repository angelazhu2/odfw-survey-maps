from pathlib import Path

import geopandas as gpd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
CRS = "EPSG:2991"

FIGSIZE, DPI = (8, 6), 100
MAP_AX = [0.01, 0.08, 0.98, 0.84]
TITLE_Y, LEGEND_Y = 0.955, 0.04

OREGON = gpd.read_file(ROOT / "data/oregon.geojson").to_crs(CRS)
OREGON_GEOM = OREGON.union_all()

OUTLINE = dict(color="#333333", linewidth=0.9)

# Discrete candidates (d1-d6): exactly these two colors.
ABSENT, PRESENT = "#ffffff", "#C2CBEE"
# Continuous candidates (c1-c3): viridis, vmin=0, vmax=1, outside Oregon masked white.
CMAP, VMIN, VMAX = "viridis", 0.0, 1.0


def _extent(pad=0.02):
    x0, y0, x1, y1 = OREGON.total_bounds
    w, h = x1 - x0, y1 - y0
    x0, x1, y0, y1 = x0 - pad * w, x1 + pad * w, y0 - pad * h, y1 + pad * h
    target = (FIGSIZE[0] * MAP_AX[2]) / (FIGSIZE[1] * MAP_AX[3])  # axes aspect in px
    w, h = x1 - x0, y1 - y0
    if w / h < target: 
        extra = (target * h - w) / 2; x0, x1 = x0 - extra, x1 + extra
    else:
        extra = (w / target - h) / 2; y0, y1 = y0 - extra, y1 + extra
    return x0, x1, y0, y1


EXTENT = _extent()


def new_map():
    fig = plt.figure(figsize=FIGSIZE, dpi=DPI, facecolor="white")
    ax = fig.add_axes(MAP_AX)
    ax.set_xlim(EXTENT[0], EXTENT[1]); ax.set_ylim(EXTENT[2], EXTENT[3])
    ax.set_aspect("equal"); ax.set_axis_off()
    return fig, ax


def finish(ax):
    OREGON.boundary.plot(ax=ax, zorder=11, **OUTLINE)
    ax.set_xlim(EXTENT[0], EXTENT[1]); ax.set_ylim(EXTENT[2], EXTENT[3])


def save(fig, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=DPI, facecolor="white", bbox_inches=None)
    plt.close(fig)
