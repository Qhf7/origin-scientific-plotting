"""
origin_style.py — Scientific plotting style & palette toolkit implementing
"Origin 学术图表" (Zhang Min, 2025) formatting and color standards.
"""

from __future__ import annotations

import os
from typing import Iterable, Sequence

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap, to_rgb
from matplotlib.ticker import AutoMinorLocator
from cycler import cycler
import numpy as np
from PIL import Image

MM_PER_INCH = 25.4

# Standard journal column widths in mm (Ch. 1 Sec. 1.2, 1.4.2; Ch. 8 Sec. 8.5)
JOURNAL_WIDTHS_MM: dict[str, float] = {
    "cell_1col": 85.0,
    "cell_1.5col": 114.0,
    "cell_2col": 174.0,
    "cell_3col_preview": 55.0,
    "nature_1col": 89.0,
    "nature_2col": 183.0,
    "pnas_2col": 178.0,
    "layout_2col": 172.0,
    "a4_word_max": 146.4,
    "subpanel_2x2": 57.0,
}

# Exact discrete palettes extracted from "Origin 学术图表"
PALETTES: dict[str, list[str]] = {
    # Origin 2025 default Color4Line / Q01 Origin (Sec. 4.1.1, 4.1.17, 7.1.1, 7.2.2)
    "color4line": [
        "#515151", "#F14040", "#1A6FDF", "#37AD6B",
        "#B177DE", "#CC9900", "#00CBCC", "#7D4E4E",
        "#8E8E00", "#FB6501", "#6699CC", "#6FB802",
    ],
    # Origin Bold1 (Sec. 4.1.3 Fig. 4-1-20a, Sec. 4.1.4)
    "bold1": [
        "#CD3337", "#34548D", "#326E3B", "#773771",
        "#F8653E", "#FAE962", "#843D3B", "#F97CA4", "#999694",
    ],
    # Lancet ggsci palette (Sec. 8.3.1 Fig. 8-3-2b exact HEX)
    "lancet": [
        "#00468B", "#ED0000", "#42B540", "#0099B4",
        "#925E9F", "#FDAF91", "#AD002A", "#ADB6B6", "#1B1919",
    ],
    # Paired Color reordered dark/light (Sec. 5.2.3 Fig. 5-2-13a, Sec. 6.1)
    "paired": [
        "#97D7F2", "#67AEE3", "#EAA5C2", "#DC4959",
        "#B3D49D", "#35B257", "#EDC194", "#F09137",
        "#BDBEDC", "#626FB3", "#F6EDAA", "#F9E753",
    ],
    "paired_light": [
        "#97D7F2", "#EAA5C2", "#B3D49D", "#EDC194", "#BDBEDC", "#F6EDAA",
    ],
    "paired_dark": [
        "#67AEE3", "#DC4959", "#35B257", "#F09137", "#626FB3", "#F9E753",
    ],
    # Candy categorical palette (Sec. 4.1.16, Sec. 6.15 Fig. 6-15-4)
    "candy": [
        "#E4302F", "#30315F", "#F5A433", "#377D43",
        "#3E3469", "#8E7F82", "#F5524F",
    ],
}

# Precomputed Origin-style lighter derived tints (Row 1/2 derived rows)
DERIVED_TINTS: dict[str, list[str]] = {
    "color4line": [
        "#A8A8A8", "#F89F9F", "#8CB7EF", "#9BD6B5",
        "#D8BBEE", "#E5CC7F", "#7FE5E5", "#BEA6A6",
        "#C6C67F", "#FDB27F", "#B2CCE5", "#B7DB80",
    ],
    "bold1": [
        "#F3B8AB", "#CBD4E0", "#C9DBB8", "#EDD1E1",
        "#FDDDAC", "#FEFBBA", "#F7D1B1", "#FDD6E2", "#EFE9DF",
    ],
    "lancet": [
        "#80A3C5", "#F68080", "#A1DAA0", "#80CCD9",
        "#C9AFCE", "#FED7C8", "#D68095", "#D6DBDB", "#8D8C8C",
    ],
}

VOLCANO_COLORS: dict[str, str] = {
    "Up": "#CD3337",
    "Down": "#326E3B",
    "No diff": "#999694",
}


def mm_to_inches(mm: float) -> float:
    """Convert millimeters to inches."""
    return mm / MM_PER_INCH


def derived_tint(color: str, amount: float = 0.50) -> tuple[float, float, float]:
    """Blend a color toward white (`amount` in [0, 1]) for Origin same-hue pairing."""
    r, g, b = to_rgb(color)
    return (
        r + (1.0 - r) * amount,
        g + (1.0 - g) * amount,
        b + (1.0 - b) * amount,
    )


def get_colormap(name: str = "viridis") -> mpl.colors.Colormap:
    """Return a continuous colormap defined in the book."""
    custom = {
        "custom_polar": LinearSegmentedColormap.from_list(
            "origin_custom_polar", ["#F44340", "#DF44EF", "#5B46EC"]
        ),
        "watermelon": LinearSegmentedColormap.from_list(
            "origin_watermelon", ["#2E8B57", "#FFFFCC", "#E34234"]
        ),
    }
    if name in custom:
        return custom[name]
    return mpl.colormaps[name]


def _resolve_font_list(preferred: str = "Arial", cjk: bool = False) -> list[str]:
    """Build font fallback stack prioritizing Arial/Helvetica or Times New Roman + CJK."""
    available = {f.name for f in font_manager.fontManager.ttflist}
    if preferred.lower().startswith("times"):
        candidates = (
            ["Songti SC", "STSong", "Arial Unicode MS", "Times New Roman", "DejaVu Serif"]
            if cjk else
            ["Times New Roman", "Nimbus Roman", "Songti SC", "STSong", "Arial Unicode MS", "DejaVu Serif"]
        )
    else:
        candidates = (
            ["Arial Unicode MS", "Hiragino Sans GB", "Noto Sans SC", "Arial", "DejaVu Sans"]
            if cjk else
            [preferred, "Arial", "Helvetica", "Helvetica Neue", "Arial Unicode MS", "Hiragino Sans GB", "Noto Sans SC", "DejaVu Sans"]
        )
    ordered = [c for c in candidates if c in available]
    if not ordered:
        ordered = ["DejaVu Sans"]
    return ordered


def apply_origin_style(
    theme: str = "origin-box",
    palette: str = "color4line",
    font: str = "Arial",
    context: str = "standard",
    cjk: bool = False,
) -> list[str]:
    """
    Configure global matplotlib rcParams to match Origin 学术图表 defaults.

    Parameters
    ----------
    theme : {'origin-box', 'origin-open', 'origin-central', 'ggplot2-gray', 'seaborn-grid'}
    palette : {'color4line', 'bold1', 'lancet', 'paired', 'candy'}
    font : {'Arial', 'Helvetica', 'Times New Roman'}
    context : {'standard', 'compact'}
        'standard' uses 7.5-9 pt fonts (single/double column >= 80 mm);
        'compact' uses 5-6 pt fonts (multi-panel subfigures <= 60 mm, Sec. 8.5.2).
    """
    colors = PALETTES.get(palette, PALETTES["color4line"])
    fonts = _resolve_font_list(font, cjk=cjk)

    if context == "compact":
        tick_fs, label_fs, legend_fs, title_fs = 5.5, 6.5, 5.5, 7.0
        axis_lw, line_lw = 0.6, 0.85
    else:
        tick_fs, label_fs, legend_fs, title_fs = 7.5, 8.5, 7.5, 9.0
        axis_lw, line_lw = 0.75, 1.0

    is_ggplot = theme == "ggplot2-gray"
    is_seaborn = theme == "seaborn-grid"
    axes_bg = "#EBEBEB" if is_ggplot else ("#EAEAF2" if is_seaborn else "#FFFFFF")
    grid_color = "#FFFFFF" if (is_ggplot or is_seaborn) else "#D9D9D9"

    mpl.rcParams.update({
        "font.family": "sans-serif" if not font.lower().startswith("times") else "serif",
        "font.sans-serif": fonts,
        "font.serif": fonts,
        "axes.unicode_minus": False,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",

        "figure.facecolor": "#FFFFFF",
        "axes.facecolor": axes_bg,
        "axes.edgecolor": "#333333" if is_ggplot else "#000000",
        "axes.linewidth": axis_lw,
        "axes.prop_cycle": cycler(color=colors),
        "axes.titlesize": title_fs,
        "axes.labelsize": label_fs,
        "axes.labelpad": 4.0,
        "axes.grid": is_ggplot or is_seaborn,
        "grid.color": grid_color,
        "grid.linewidth": 0.6 if (is_ggplot or is_seaborn) else 0.45,
        "grid.linestyle": "-" if (is_ggplot or is_seaborn) else "--",

        "xtick.labelsize": tick_fs,
        "ytick.labelsize": tick_fs,
        "xtick.direction": "out" if (is_ggplot or is_seaborn) else "in",
        "ytick.direction": "out" if (is_ggplot or is_seaborn) else "in",
        "xtick.major.size": 3.5,
        "ytick.major.size": 3.5,
        "xtick.minor.size": 2.0,
        "ytick.minor.size": 2.0,
        "xtick.major.width": axis_lw,
        "ytick.major.width": axis_lw,
        "xtick.minor.width": axis_lw * 0.75,
        "ytick.minor.width": axis_lw * 0.75,
        "xtick.major.pad": 3.5,
        "ytick.major.pad": 3.5,

        "lines.linewidth": line_lw,
        "lines.markersize": 4.5,
        "patch.linewidth": 0.7,
        "errorbar.capsize": 3.0,

        "legend.fontsize": legend_fs,
        "legend.frameon": True,
        "legend.facecolor": "#FFFFFF",
        "legend.edgecolor": "#000000",
        "legend.framealpha": 1.0,
        "legend.fancybox": False,
        "legend.borderpad": 0.4,
        "legend.handlelength": 1.6,
    })
    return colors


def style_axes(
    ax: plt.Axes,
    theme: str = "origin-box",
    ticks_top_right: bool = False,
    minor_ticks: bool = True,
    minor_x: bool | None = None,
    minor_y: bool | None = None,
    grid: bool | None = None,
    central_origin: tuple[float, float] | None = None,
) -> plt.Axes:
    """
    Apply Origin axis frame, inward tick direction, minor ticks, and optional central axes.
    """
    if theme in ("ggplot2-gray", "seaborn-grid"):
        if theme == "seaborn-grid":
            for side in ("top", "right", "bottom", "left"):
                ax.spines[side].set_visible(False)
        else:
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
        ax.grid(True, which="major", color="#FFFFFF", linewidth=0.7, zorder=0)
        ax.set_axisbelow(True)
        return ax

    if theme == "origin-open":
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["bottom"].set_visible(True)
        ax.spines["left"].set_visible(True)
        ax.tick_params(
            axis="both", which="both", direction="in",
            top=False, right=False, bottom=True, left=True,
        )
    elif theme == "origin-central":
        for side in ("top", "right", "bottom", "left"):
            ax.spines[side].set_visible(True)
        ax.tick_params(
            axis="both", which="both", direction="in",
            top=ticks_top_right, right=ticks_top_right, bottom=True, left=True,
        )
        cx, cy = central_origin if central_origin is not None else (0.0, 0.0)
        lw = ax.spines["bottom"].get_linewidth()
        ax.axhline(cy, color="#000000", linewidth=lw, zorder=1)
        ax.axvline(cx, color="#000000", linewidth=lw, zorder=1)
    else:
        # Default 'origin-box': 4-sided box, inward ticks on bottom/left, tickless top/right
        for side in ("top", "right", "bottom", "left"):
            ax.spines[side].set_visible(True)
        ax.tick_params(
            axis="both", which="both", direction="in",
            top=ticks_top_right, right=ticks_top_right, bottom=True, left=True,
        )

    use_minor_x = minor_ticks if minor_x is None else minor_x
    use_minor_y = minor_ticks if minor_y is None else minor_y

    if use_minor_x:
        if not isinstance(ax.xaxis.get_major_locator(), mpl.ticker.FixedLocator):
            ax.xaxis.set_minor_locator(AutoMinorLocator(2))
    else:
        ax.tick_params(axis="x", which="minor", length=0)

    if use_minor_y:
        if not isinstance(ax.yaxis.get_major_locator(), mpl.ticker.FixedLocator):
            ax.yaxis.set_minor_locator(AutoMinorLocator(2))
    else:
        ax.tick_params(axis="y", which="minor", length=0)

    if grid is True:
        ax.grid(True, which="major", color="#D9D9D9", linestyle="--", linewidth=0.45, alpha=0.7, zorder=0)
        ax.set_axisbelow(True)
    elif grid is False:
        ax.grid(False)

    return ax


def style_legend(
    ax: plt.Axes,
    frameon: bool = True,
    loc: str = "best",
    edgecolor: str = "#000000",
    linewidth: float = 0.6,
    **kwargs,
) -> mpl.legend.Legend | None:
    """Create and format a crisp Origin-style legend."""
    handles, labels = ax.get_legend_handles_labels()
    if not handles:
        return None
    leg = ax.legend(loc=loc, frameon=frameon, **kwargs)
    if frameon and leg is not None:
        frame = leg.get_frame()
        frame.set_edgecolor(edgecolor)
        frame.set_linewidth(linewidth)
        frame.set_facecolor("#FFFFFF")
    return leg


def create_origin_figure(
    width_mm: float | str = "cell_1col",
    aspect: float = 0.75,
    nrows: int = 1,
    ncols: int = 1,
    theme: str = "origin-box",
    palette: str = "color4line",
    font: str = "Arial",
    context: str | None = None,
    cjk: bool = False,
    **subplots_kw,
) -> tuple[plt.Figure, plt.Axes | np.ndarray]:
    """
    Create a figure sized to exact physical millimeters with Origin styling applied.
    """
    w_mm = JOURNAL_WIDTHS_MM[width_mm] if isinstance(width_mm, str) else float(width_mm)
    h_mm = w_mm * aspect
    if context is None:
        sub_w = w_mm / max(ncols, 1)
        context = "compact" if sub_w <= 60.0 else "standard"

    apply_origin_style(theme=theme, palette=palette, font=font, context=context, cjk=cjk)
    fig, axes = plt.subplots(
        nrows, ncols,
        figsize=(mm_to_inches(w_mm), mm_to_inches(h_mm)),
        **subplots_kw,
    )
    for ax in np.atleast_1d(axes).ravel():
        style_axes(ax, theme=theme)
    return fig, axes


def add_panel_label(
    ax: plt.Axes,
    label: str,
    inside: bool = False,
    fontsize: float | None = None,
    x_offset: float | None = None,
    y_offset: float | None = None,
) -> mpl.text.Text:
    """Add Cell/Nature uppercase panel letter (`A`, `B`) or `(a)` label."""
    fs = fontsize if fontsize is not None else mpl.rcParams["axes.titlesize"] + 1.5
    if inside:
        x = 0.04 if x_offset is None else x_offset
        y = 0.96 if y_offset is None else y_offset
        ha, va = "left", "top"
    else:
        x = -0.14 if x_offset is None else x_offset
        y = 1.06 if y_offset is None else y_offset
        ha, va = "left", "bottom"
    return ax.text(
        x, y, label, transform=ax.transAxes,
        fontsize=fs, fontweight="bold", ha=ha, va=va, color="#000000",
    )


def add_significance_bracket(
    ax: plt.Axes,
    x1: float,
    x2: float,
    y: float,
    text: str,
    tip_height: float | None = None,
    lw: float = 0.75,
    fontsize: float | None = None,
    color: str = "#000000",
) -> None:
    """Draw Origin-style capped significance bracket (`添加星号括号`, Fig. 3-5-4)."""
    ymin, ymax = ax.get_ylim()
    span = ymax - ymin if ymax > ymin else 1.0
    th = tip_height if tip_height is not None else 0.025 * span
    fs = fontsize if fontsize is not None else mpl.rcParams["axes.labelsize"]
    ax.plot([x1, x1, x2, x2], [y - th, y, y, y - th], color=color, linewidth=lw, clip_on=False)
    ax.text(
        0.5 * (x1 + x2), y + 0.008 * span, text,
        ha="center", va="bottom", fontsize=fs, color=color,
    )


def add_reference_line(
    ax: plt.Axes,
    value: float,
    axis: str = "y",
    label: str | None = None,
    color: str = "#F14040",
    linestyle: str = "--",
    linewidth: float = 0.85,
    shade_below: bool = False,
    shade_alpha: float = 0.16,
) -> None:
    """Draw Origin `参照线` with optional region shading and text label (Sec. 4.1.1, 4.1.4)."""
    if axis == "y":
        ax.axhline(value, color=color, linestyle=linestyle, linewidth=linewidth, zorder=2)
        if shade_below:
            ymin, _ = ax.get_ylim()
            ax.axhspan(ymin, value, color=color, alpha=shade_alpha, zorder=0)
        if label:
            xmin, xmax = ax.get_xlim()
            ax.text(
                xmax - 0.02 * (xmax - xmin), value, f" {label}",
                va="bottom", ha="right", fontsize=mpl.rcParams["xtick.labelsize"], color=color,
            )
    else:
        ax.axvline(value, color=color, linestyle=linestyle, linewidth=linewidth, zorder=2)
        if shade_below:
            xmin, _ = ax.get_xlim()
            ax.axvspan(xmin, value, color=color, alpha=shade_alpha, zorder=0)
        if label:
            ymin, ymax = ax.get_ylim()
            ax.text(
                value, ymax - 0.02 * (ymax - ymin), f" {label}",
                va="top", ha="left", fontsize=mpl.rcParams["xtick.labelsize"], color=color,
            )


def add_point_callout(
    ax: plt.Axes,
    x: float,
    y: float,
    text: str,
    xytext: tuple[float, float] = (14, 10),
    color: str = "#F14040",
    fontsize: float | None = None,
) -> None:
    """Highlight an outlier/key point with `alpha=1.0` and leader line (`指引线`, Fig. 4-1-4h)."""
    fs = fontsize if fontsize is not None else mpl.rcParams["xtick.labelsize"]
    ax.scatter([x], [y], facecolor=derived_tint(color, 0.45), edgecolor=color, s=26, linewidth=0.9, zorder=5)
    ax.annotate(
        text, xy=(x, y), xytext=xytext, textcoords="offset points",
        fontsize=fs, color="#000000",
        arrowprops=dict(arrowstyle="-", color="#333333", lw=0.6, shrinkA=0, shrinkB=3),
        zorder=6,
    )


def plot_origin_boxplot(
    ax: plt.Axes,
    groups: Sequence[Sequence[float]],
    labels: Sequence[str] | None = None,
    palette: str = "color4line",
    show_points: bool = True,
    show_mean: bool = True,
    width: float = 0.45,
    seed: int = 42,
) -> dict:
    """
    Draw Origin-style box plot with same-hue light fill, dark outline, optional
    adjacent/overlaid jittered scatter, and mean square marker (Sec. 7.1.2-7.1.3).
    """
    edge_colors = PALETTES.get(palette, PALETTES["color4line"])
    fill_colors = DERIVED_TINTS.get(palette)
    n = len(groups)
    positions = np.arange(1, n + 1, dtype=float)
    x_pos = positions - 0.14 if show_points else positions

    bp = ax.boxplot(
        groups,
        positions=x_pos,
        widths=width * (0.75 if show_points else 1.0),
        patch_artist=True,
        showfliers=not show_points,
        showmeans=show_mean,
        meanprops=dict(marker="s", markersize=3.5, markerfacecolor="#FFFFFF", markeredgecolor="#000000", markeredgewidth=0.7),
        medianprops=dict(color="#000000", linewidth=1.1),
        whiskerprops=dict(linewidth=0.75),
        capprops=dict(linewidth=0.75),
    )

    rng = np.random.default_rng(seed)
    for i, patch in enumerate(bp["boxes"]):
        ec = edge_colors[i % len(edge_colors)]
        fc = fill_colors[i % len(fill_colors)] if fill_colors else derived_tint(ec, 0.50)
        patch.set_facecolor(fc)
        patch.set_edgecolor(ec)
        patch.set_linewidth(0.85)
        bp["medians"][i].set_color(ec)
        for j in (2 * i, 2 * i + 1):
            bp["whiskers"][j].set_color(ec)
            bp["caps"][j].set_color(ec)

        if show_points:
            vals = np.asarray(groups[i], dtype=float)
            jitter = rng.normal(loc=positions[i] + 0.18, scale=0.04, size=len(vals))
            ax.scatter(
                jitter, vals, s=12, alpha=0.55,
                facecolor=fc, edgecolor=ec, linewidth=0.5, zorder=3,
            )

    ax.set_xticks(positions)
    if labels is not None:
        ax.set_xticklabels(labels)
    ax.tick_params(axis="x", which="minor", length=0)
    ax.set_xlim(0.4, n + 0.6)
    return bp


def save_publication_figure(
    fig: plt.Figure,
    out_prefix: str,
    formats: Iterable[str] = ("png", "svg", "pdf", "tiff"),
    dpi: int = 600,
    tight_pad: float = 0.06,
) -> list[str]:
    """
    Export figure in publication formats:
      - Vector: SVG, PDF (embedded TrueType fonts)
      - Raster: RGB TIFF with LZW compression (`compression='tiff_lzw'`), PNG preview
    """
    os.makedirs(os.path.dirname(os.path.abspath(out_prefix)), exist_ok=True)
    saved: list[str] = []
    fmts = [f.lower().lstrip(".") for f in formats]

    # Save PNG first if requested or needed as source for LZW-compressed RGB TIFF
    need_tiff = "tiff" in fmts or "tif" in fmts
    png_path = f"{out_prefix}.png"
    if "png" in fmts or need_tiff:
        fig.savefig(png_path, dpi=dpi, bbox_inches="tight", pad_inches=tight_pad, facecolor="#FFFFFF")
        if "png" in fmts:
            saved.append(png_path)

    for fmt in fmts:
        if fmt in ("svg", "pdf", "eps"):
            out_path = f"{out_prefix}.{fmt}"
            fig.savefig(out_path, format=fmt, bbox_inches="tight", pad_inches=tight_pad, facecolor="#FFFFFF")
            saved.append(out_path)
        elif fmt in ("tiff", "tif"):
            out_path = f"{out_prefix}.{fmt}"
            with Image.open(png_path) as im:
                rgb_im = im.convert("RGB")
                rgb_im.save(out_path, format="TIFF", compression="tiff_lzw", dpi=(dpi, dpi))
            saved.append(out_path)
            if "png" not in fmts and os.path.exists(png_path):
                os.remove(png_path)

    return saved
