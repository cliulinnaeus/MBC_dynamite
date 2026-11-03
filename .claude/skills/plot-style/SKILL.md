---
name: plot-style
description: House plotting style for this repo (Nature-style, modelled on Nature 2025 doi:10.1038/s41586-025-09524-8). Use for EVERY matplotlib figure made in this project — notebook cells, scripts, saved PNG/PDF — including edits to existing plotting code. Covers loading the style config, palette, marker/legend/label conventions, multi-panel layout, and the render-and-inspect check.
---

# Plot style

Every figure in this repo uses one house style. Config lives in two files at the repo root:

- `styles/nature.mplstyle` — all rcParams (fonts, frame, ticks, legend, savefig).
- `plot_style.py` — loads the style, plus palette and helpers rcParams cannot express.

Do not inline rcParams dicts in notebooks; change the `.mplstyle` instead so every figure stays consistent.

## Load it

Notebooks put the repo root on `sys.path` in their first cell (`sys.path.insert(0, ".../../..")`). Then:

```python
from plot_style import use_style, style_context, NAVY, CRIMSON, SKY, GREEN, GRAY, PALETTE, GUIDE, edge, sequential, panel_label

use_style()                 # once, in the imports cell: applies to every later figure
# or per figure:
with style_context():
    fig, axes = plt.subplots(...)
    ...
    plt.show()
```

`style_context()` matters when a notebook already set other rcParams; `plt.show()` must be inside the `with` block.

## Conventions

| Element | Rule |
|---|---|
| Font | Arial, regular weight. Never bold except panel letters (`panel_label`). |
| Math | Variables italic via mathtext (`$J^{ij}_{zz}$`, `$t$`); units upright in parentheses outside `$…$`: `$t$ (μs)`, `$\Omega$ = 2.828 MHz`. |
| Frame | Closed thin black box, inward ticks on all sides (from the style; don't remove spines). |
| Titles | Condition shared by every panel (e.g. the time slice) goes in `fig.suptitle(r"$t$ = 200 μs")`: short, regular weight, size from `figure.titlesize`; call it before `tight_layout`, which makes room for it. No descriptive sentence titles. Column headers via `ax.set_title` on the top row only; row labels as rotated text right of the last column (`ax.text(1.06, 0.5, ..., rotation=270, transform=ax.transAxes)`). |
| Markers | Circles, `fmt="o"`, edge = `edge(color)`, `mew=0.6`, `ms` 6–7. Key series drawn on top with higher `zorder`. |
| Colours | Two-category: `NAVY` (bulk/background series) + `CRIMSON` (highlighted series). More categories: `PALETTE` order. Ordered sweeps (Ω, L, t): `sequential(n)` dark → light. |
| Error bars | Standard error of the mean; `elinewidth=0.8`, no caps (style sets `capsize 0`). |
| Guides | Zero lines / reference fits: `ax.axhline(0, **GUIDE)`. |
| Legend | Frameless, inside the first panel where data is sparse; series names only (shared context goes in the suptitle). |
| Variants | Same figure at several parameter values (e.g. t = 100, 200 μs): wrap the plot in a function taking that parameter and call it once per cell — never copy-paste the plotting cell. |
| Text | En dash in bond / pair names: "P1–P1", "NV–P1". Minus signs are proper (style sets `axes.unicode_minus`). |
| Multi-panel | ~3 in wide × 2.5 in tall per panel; `sharex`/`sharey="row"` where comparable; finish with `fig.tight_layout(h_pad=0.6, w_pad=0.4)`. Use `panel_label(ax, "a")` only for figures meant for a paper/talk. |
| Saving | `fig.savefig(path)` — style already sets 300 dpi, tight bbox, editable fonts (pdf/ps fonttype 42). Prefer PDF for vector output. |

## Template

```python
with style_context():
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(3 * n_cols, 2.5 * n_rows),
                             sharex=True, sharey="row", squeeze=False)
    for r, row_key in enumerate(rows):
        for c, col_key in enumerate(cols):
            ax = axes[r, c]
            ax.axhline(0, **GUIDE)
            ax.errorbar(x_bg, y_bg, yerr=e_bg, fmt="o", ms=6, color=NAVY, alpha=0.75,
                        mec=edge(NAVY), elinewidth=0.8, label="P1–P1", zorder=2)
            ax.errorbar(x_hi, y_hi, yerr=e_hi, fmt="o", ms=7, color=CRIMSON,
                        mec=edge(CRIMSON), elinewidth=0.8, label="NV–P1", zorder=4)
            if r == 0:
                ax.set_title(rf"$\Omega$ = {col_key} MHz")
            if r == n_rows - 1:
                ax.set_xlabel(r"$J^{ij}_{zz}$ (MHz)")
            if c == 0:
                ax.set_ylabel(r"$E^{ij}(t)\,/\,|J^{ij}_{zz}|$")
            if c == n_cols - 1:
                ax.text(1.06, 0.5, f"seed {row_key}", transform=ax.transAxes, rotation=270, va="center", ha="left")
    axes[0, 0].legend(loc="lower left")
    fig.suptitle(r"$t$ = 200 μs")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    plt.show()
```

Reference implementation: the bond-correlation cell in `notebooks/analysis/thermalization_and_isolated_spins.ipynb`.

## Check before handing over

Render the figure headless and look at it (Read the PNG) before telling the user it's done:

```bash
cd notebooks/analysis && MPLBACKEND=Agg ~/anaconda3/envs/py312/bin/python <script that execs the cells and savefig(..., dpi=90)>
```

Look for: overlapping labels, legend covering data, empty gaps from title/legend placement, math that renders upright (means the italic font wasn't found — check `font_manager.findfont("Arial:italic")`).

## Gotchas

- Helvetica on macOS ships as a `.ttc`; matplotlib only sees its regular face, so italic math falls back to upright. That's why the style uses Arial.
- `.mplstyle` treats `#` as a comment: colours in `axes.prop_cycle` are written without `#`.
- `mathtext.default: it` makes bare letters in `$…$` italic; wrap words that should be upright in `\mathrm{}` (e.g. `$E_\mathrm{NV}$`).
