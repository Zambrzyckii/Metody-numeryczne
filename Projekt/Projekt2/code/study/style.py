"""Fonts, sizes, palette and method roles of the charts (docs 3.2, 3.6)."""

from __future__ import annotations

from pathlib import Path

# Palette of slides/common/mnstyle.sty (docs/presentation-style.md 3.2).
MN_PRIMARY = "#173D56"
MN_TEXT = "#182A3B"
MN_MUTED = "#4E6B7E"
MN_SELL = "#C13F4B"
MN_SIGNAL = "#C26A1A"
MN_GRID = "#DCE3E8"

# Role of each series: colour, line style, marker, line width in pt.
# Failed runs use the colour of the method with the cross marker.
METHOD_STYLES = {
    "LU": {
        "color": MN_PRIMARY, "linestyle": "-", "marker": "o", "linewidth": 1.4,
    },
    "Jacobi": {
        "color": MN_MUTED, "linestyle": "--", "marker": "s", "linewidth": 1.4,
    },
    "Gauss-Seidel": {
        "color": MN_SIGNAL, "linestyle": "-.", "marker": "^", "linewidth": 1.4,
    },
    "CG": {
        "color": MN_SELL, "linestyle": ":", "marker": "D", "linewidth": 1.8,
    },
}
THRESHOLD_STYLE = {"color": MN_TEXT, "linestyle": ":", "linewidth": 0.8}
FAILED_MARKER = "x"

# Sizes in pt and in mm of the chart PDFs (docs/requirements-charts.md 3.6).
TICK_SIZE = 8
LABEL_SIZE = 9
TITLE_SIZE = 9
MARKER_SIZE = 5.5
FAILED_MARKER_SIZE = 6.0  # the cross is larger than the success markers
FAILED_MARKER_WIDTH = 1.6
ANNOTATION_SIZE = 8
FULL_WIDTH_MM = 144.0
MAP_HEIGHT_MM = 64.0
MAP_WIDTH_MM = 100.0  # A1_A2.pdf, tall narrow domain, at most 144 mm

FONT_DIRECTORY = Path("/usr/share/texmf-dist/fonts/opentype/public/tex-gyre")
FONT_FILES = ("texgyreheros-regular.otf", "texgyreheros-bold.otf")
FONT_FAMILY = "TeX Gyre Heros"


def failed_label(status: str, detail: str | None = None) -> str:
    """Text next to a failed run, the status and optionally one detail."""
    return status if detail is None else f"{status}, {detail}"


def mm_to_inch(value: float) -> float:
    """Millimetres to the inches that matplotlib expects."""
    return value / 25.4


def apply_style() -> None:
    """Loads TeX Gyre Heros if present and sets the sizes, else falls back."""
    import matplotlib as mpl
    from matplotlib import font_manager

    loaded = False
    for name in FONT_FILES:
        path = FONT_DIRECTORY / name
        if path.is_file():
            font_manager.fontManager.addfont(str(path))
            loaded = True
    if loaded:
        mpl.rcParams["font.family"] = "sans-serif"
        mpl.rcParams["font.sans-serif"] = [FONT_FAMILY, "DejaVu Sans"]
    mpl.rcParams.update(
        {
            "font.size": TICK_SIZE,
            "xtick.labelsize": TICK_SIZE,
            "ytick.labelsize": TICK_SIZE,
            "axes.labelsize": LABEL_SIZE,
            "axes.titlesize": TITLE_SIZE,
            "axes.titleweight": "bold",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": MN_TEXT,
            "axes.labelcolor": MN_TEXT,
            "text.color": MN_TEXT,
            "xtick.color": MN_TEXT,
            "ytick.color": MN_TEXT,
            "axes.grid.axis": "y",
            "grid.color": MN_GRID,
            "legend.frameon": False,
            "legend.fontsize": TICK_SIZE,
        }
    )
