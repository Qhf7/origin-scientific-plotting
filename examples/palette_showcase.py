"""
palette_showcase.py — Generates a visual reference card of all discrete palettes,
continuous colormaps, and axis themes implemented in origin_style.py.
"""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from origin_style import (
    PALETTES,
    DERIVED_TINTS,
    apply_origin_style,
    get_colormap,
    mm_to_inches,
    style_axes,
)


def make_palette_showcase(out_path: str) -> str:
    apply_origin_style(theme="origin-box", palette="color4line", font="Arial", context="standard")
    fig = plt.figure(figsize=(mm_to_inches(174), mm_to_inches(112)), facecolor="#FFFFFF")

    # Top block: Discrete Palettes (5 rows)
    ax_pal = fig.add_axes([0.03, 0.45, 0.94, 0.50])
    ax_pal.axis("off")
    ax_pal.set_xlim(0, 12.6)
    ax_pal.set_ylim(-0.2, 5.4)

    ax_pal.text(
        0.0, 5.25, "Discrete Palettes & Same-Hue Derived Tints (OriginLab 2025 Standard)",
        fontsize=9.5, fontweight="bold", va="bottom", color="#1B1919",
    )

    palette_rows = [
        ("color4line", "Color4Line (Default)", True),
        ("bold1", "Bold1 (Grouped / Volcano)", True),
        ("lancet", "Lancet (ggsci)", True),
        ("paired", "Paired Color (Light / Dark Pairs)", False),
        ("candy", "Candy (Categorical)", False),
    ]

    for row_idx, (key, title, has_tint) in enumerate(palette_rows):
        y = 4.25 - row_idx * 0.96
        colors = PALETTES[key]
        tints = DERIVED_TINTS.get(key)
        ax_pal.text(0.0, y + 0.56, title, fontsize=7.5, fontweight="bold", color="#222222", va="bottom")

        box_w = 0.92
        gap = 0.08
        for i, hex_c in enumerate(colors):
            x = i * (box_w + gap)
            h_main = 0.30 if has_tint else 0.44
            y_main = y + (0.20 if has_tint else 0.06)
            rect = mpatches.FancyBboxPatch(
                (x, y_main), box_w, h_main,
                boxstyle="round,pad=0.01,rounding_size=0.04",
                facecolor=hex_c, edgecolor="#222222", linewidth=0.45,
            )
            ax_pal.add_patch(rect)
            # Choose contrasting label color inside swatch
            r, g, b = plt.matplotlib.colors.to_rgb(hex_c)
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            txt_c = "#111111" if lum > 0.58 else "#FFFFFF"
            ax_pal.text(
                x + box_w / 2, y_main + h_main / 2, hex_c,
                fontsize=5.2, fontweight="bold", ha="center", va="center", color=txt_c,
            )
            if has_tint and tints is not None:
                rect_t = mpatches.Rectangle(
                    (x + 0.02, y + 0.03), box_w - 0.04, 0.14,
                    facecolor=tints[i], edgecolor=hex_c, linewidth=0.45,
                )
                ax_pal.add_patch(rect_t)

    # Middle block: Continuous Colormaps
    cmaps = [
        ("viridis", "viridis"),
        ("viridis_r", "viridis_r (P-value)"),
        ("custom_polar", "custom_polar (4.1.10)"),
        ("watermelon", "watermelon (4.1.32)"),
    ]
    grad = np.linspace(0, 1, 256).reshape(1, -1)
    for idx, (ckey, clabel) in enumerate(cmaps):
        x0 = 0.03 + idx * 0.24
        ax_c = fig.add_axes([x0, 0.30, 0.215, 0.045])
        ax_c.imshow(grad, aspect="auto", cmap=get_colormap(ckey))
        ax_c.set_xticks([])
        ax_c.set_yticks([])
        for sp in ax_c.spines.values():
            sp.set_linewidth(0.6)
            sp.set_edgecolor("#222222")
        ax_c.set_title(clabel, fontsize=7.0, pad=3.0, loc="left", color="#222222")

    fig.text(
        0.03, 0.38, "Continuous Colormaps",
        fontsize=8.5, fontweight="bold", color="#1B1919",
    )

    # Bottom block: 5 Axis Themes
    fig.text(
        0.03, 0.22, "Built-in Axis & Grid Themes",
        fontsize=8.5, fontweight="bold", color="#1B1919",
    )
    themes = ["origin-box", "origin-open", "origin-central", "ggplot2-gray", "seaborn-grid"]
    xs = np.linspace(-2, 2, 40)
    ys = np.sin(xs) * 1.2
    for idx, th in enumerate(themes):
        x0 = 0.03 + idx * 0.192
        apply_origin_style(theme=th, palette="color4line", font="Arial", context="compact")
        ax_t = fig.add_axes([x0, 0.04, 0.162, 0.14])
        style_axes(ax_t, theme=th, central_origin=(0.0, 0.0))
        ax_t.plot(xs, ys, color="#1A6FDF", linewidth=1.0)
        ax_t.set_xlim(-2.2, 2.2)
        ax_t.set_ylim(-1.6, 1.6)
        ax_t.set_title(th, fontsize=7.0, fontweight="bold", pad=3.5, color="#1B1919")

    fig.savefig(out_path, dpi=240, bbox_inches="tight", pad_inches=0.06, facecolor="#FFFFFF")
    plt.close(fig)
    return out_path


if __name__ == "__main__":
    out_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "origin_palettes_showcase.png")
    print("Saved:", make_palette_showcase(out_p))
