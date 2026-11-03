"""
House plotting style for MBC_dynamite figures.
==============================================

Nature-style look (cf. Nature 2025, doi:10.1038/s41586-025-09524-8): Arial text
with italic math, regular weight, closed thin black frame with inward ticks,
edged circle markers in a navy / crimson palette, frameless legends, no figure
titles. The rcParams live in styles/nature.mplstyle; this module adds the
palette and small helpers that rcParams cannot express.

Usage (notebooks already put the repo root on sys.path):

    from plot_style import use_style, NAVY, CRIMSON, edge, panel_label

    use_style()                      # whole notebook
    # or: with style_context(): ...  # one figure only

    ax.errorbar(x, y, yerr, fmt="o", color=NAVY, mec=edge(NAVY), label="P1–P1")
    panel_label(ax, "a")
"""

from pathlib import Path
from typing import Sequence

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.colors import LinearSegmentedColormap, to_hex, to_rgb

STYLE_PATH = Path(__file__).resolve().parent / "styles" / "nature.mplstyle"

# Palette sampled from the reference paper's figures.
NAVY = "#243c84"
CRIMSON = "#e42454"
SKY = "#3c84b4"
LIGHT_BLUE = "#6cb4e4"
GREEN = "#0c6c3c"
GRAY = "#8c8c8c"
SALMON = "#f4a0a0"
PALETTE = [NAVY, CRIMSON, SKY, GREEN, GRAY, SALMON, LIGHT_BLUE]  # same order as axes.prop_cycle

# Reference lines (zero lines, fits drawn as guides).
GUIDE = dict(color="0.6", ls="--", lw=0.8, zorder=1)


def use_style() -> None:
    """Apply the house style globally (rest of the notebook / script)."""
    plt.style.use(STYLE_PATH)


def style_context():
    """Context manager applying the house style to the figures built inside it."""
    return plt.style.context(STYLE_PATH)


def edge(color: str, darken: float = 0.55) -> str:
    """Darker shade of `color` for marker edges (the paper's edged-marker look).

    Parameters
    ----------
    color : str
        Any matplotlib colour.
    darken : float
        Fraction of black mixed in, 0 = unchanged, 1 = black.
    """
    return to_hex(np.array(to_rgb(color)) * (1.0 - darken))


def sequential(n: int, colors: Sequence[str] = ("#000000", NAVY, SKY, LIGHT_BLUE)) -> list[str]:
    """`n` colours for an ordered series (e.g. a parameter sweep), dark -> light.

    Mirrors the paper's black -> navy -> light-blue ramps.
    """
    cmap = LinearSegmentedColormap.from_list("house_seq", list(colors))
    return [to_hex(cmap(x)) for x in np.linspace(0.0, 1.0, n)]


def panel_label(ax: Axes, letter: str, x: float = -0.18, y: float = 1.04, size: float | None = None) -> None:
    """Bold lowercase panel letter at the top-left corner, outside the axes.

    The only bold text in the style. `x`, `y` are in axes coordinates.
    """
    ax.text(x, y, letter, transform=ax.transAxes, fontweight="bold", va="bottom", ha="left",
            fontsize=size if size is not None else plt.rcParams["axes.labelsize"] + 2)
