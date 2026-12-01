"""
demo_gallery.py — Generates a 2x2 double-column (174 mm) publication composite
demonstrating Origin 学术图表 styling, palettes, annotations, and export formats.
"""

import os
import sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from origin_style import (
    PALETTES,
    DERIVED_TINTS,
    VOLCANO_COLORS,
    add_panel_label,
    add_point_callout,
    add_reference_line,
    add_significance_bracket,
    create_origin_figure,
    plot_origin_boxplot,
    save_publication_figure,
    style_axes,
    style_legend,
)


def make_demo_composite(out_dir: str) -> list[str]:
    rng = np.random.default_rng(2025)

    fig, axes = create_origin_figure(
        width_mm="cell_2col",
        aspect=0.72,
        nrows=2,
        ncols=2,
        theme="origin-box",
        palette="color4line",
        font="Arial",
        context="standard",
    )
    fig.subplots_adjust(wspace=0.34, hspace=0.38)

    # Panel A: Grouped Scatter (Sec. 4.1.1 & 4.1.3: Bold1, 50% alpha, same-hue fill/edge, callout)
    ax = axes[0, 0]
    male_h = rng.normal(177.5, 6.8, 120)
    male_w = 0.85 * male_h - 75.0 + rng.normal(0, 6.2, 120)
    fem_h = rng.normal(164.5, 6.0, 120)
    fem_w = 0.78 * fem_h - 71.0 + rng.normal(0, 5.5, 120)

    ax.scatter(
        male_h, male_w, s=22, alpha=0.50,
        edgecolor=PALETTES["bold1"][0], facecolor=DERIVED_TINTS["bold1"][0],
        linewidth=0.75, label="Male",
    )
    ax.scatter(
        fem_h, fem_w, s=22, alpha=0.50,
        edgecolor=PALETTES["bold1"][1], facecolor=DERIVED_TINTS["bold1"][1],
        linewidth=0.75, label="Female",
    )
    add_reference_line(ax, 70.0, axis="y", label="Mean", color="#CD3337", linestyle="--")
    top_idx = int(np.argmax(male_w))
    add_point_callout(
        ax, male_h[top_idx], male_w[top_idx],
        f"({male_h[top_idx]:.1f}, {male_w[top_idx]:.1f})",
        xytext=(-52, -10), color="#ED0000",
    )
    ax.set_xlabel("Height (cm)")
    ax.set_ylabel("Weight (kg)")
    style_legend(ax, loc="upper left")
    add_panel_label(ax, "A")

    # Panel B: Volcano Plot (Sec. 4.1.4: Bold1 reordered, threshold lines, top gene labels)
    ax = axes[0, 1]
    n_genes = 450
    log2fc = rng.normal(0, 1.35, n_genes)
    pvals = 10 ** (-np.abs(log2fc) * rng.uniform(0.6, 2.4, n_genes) - rng.uniform(0, 1.4, n_genes))
    pvals = np.clip(pvals, 1e-12, 1.0)
    neg_log10_p = -np.log10(pvals)

    up = (pvals < 0.05) & (log2fc >= 1.0)
    down = (pvals < 0.05) & (log2fc <= -1.0)
    nodiff = ~(up | down)

    for mask, name in [(down, "Down"), (up, "Up"), (nodiff, "No diff")]:
        ax.scatter(
            log2fc[mask], neg_log10_p[mask], s=14, alpha=0.50,
            color=VOLCANO_COLORS[name], edgecolors="none", label=name,
        )
    ax.axvline(-1.0, color="#515151", linestyle="--", linewidth=0.7)
    ax.axvline(1.0, color="#515151", linestyle="--", linewidth=0.7)
    ax.axhline(-np.log10(0.05), color="#515151", linestyle="--", linewidth=0.7)
    ax.set_ylim(-0.4, max(neg_log10_p) + 1.4)
    best_up = int(np.argmax(np.where(up, neg_log10_p, -1)))
    add_point_callout(
        ax, log2fc[best_up], neg_log10_p[best_up], "ZFPM2",
        xytext=(-34, -8), color=VOLCANO_COLORS["Up"], fontsize=6.8,
    )
    ax.set_xlabel(r"$\log_2$(Fold Change)")
    ax.set_ylabel(r"$-\log_{10}$(P-value)")
    style_legend(ax, loc="upper left")
    add_panel_label(ax, "B")

    # Panel C: Grouped Bar + Significance Bracket (Sec. 5.2.1 & 8.3.1 Lancet + Fig. 3-5-4)
    ax = axes[1, 0]
    cats = ["Control", "Low", "Medium", "High"]
    x = np.arange(len(cats))
    bw = 0.34
    y1 = np.array([12.4, 15.8, 21.3, 27.6])
    e1 = np.array([1.2, 1.5, 1.8, 2.1])
    y2 = np.array([11.9, 13.6, 16.4, 19.2])
    e2 = np.array([1.1, 1.3, 1.5, 1.7])

    c_lancet = PALETTES["lancet"]
    ax.bar(
        x - bw / 2, y1, width=bw, yerr=e1, capsize=2.5,
        color=c_lancet[0], edgecolor="#000000", linewidth=0.65,
        error_kw=dict(lw=0.7, capthick=0.7), label="Group I",
    )
    ax.bar(
        x + bw / 2, y2, width=bw, yerr=e2, capsize=2.5,
        color=c_lancet[1], edgecolor="#000000", linewidth=0.65,
        error_kw=dict(lw=0.7, capthick=0.7), label="Group II",
    )
    ax.set_xticks(x)
    ax.set_xticklabels(cats)
    ax.tick_params(axis="x", which="minor", length=0)
    ax.set_ylim(0, 36)
    add_significance_bracket(ax, 2 - bw / 2, 2 + bw / 2, 25.0, "**")
    add_significance_bracket(ax, 3 - bw / 2, 3 + bw / 2, 31.5, "***")
    ax.set_xlabel("Treatment Dose")
    ax.set_ylabel("Response (a.u.)")
    style_legend(ax, loc="upper left")
    add_panel_label(ax, "C")

    # Panel D: Origin Box + Jittered Data (Sec. 7.1.2-7.1.3: Color4Line same-hue pairing)
    ax = axes[1, 1]
    g1 = rng.normal(176, 6.5, 35)
    g2 = rng.normal(165, 5.8, 35)
    g3 = rng.normal(181, 6.0, 35)
    plot_origin_boxplot(ax, [g1, g2, g3], labels=["WT", "KO", "Rescue"], palette="color4line")
    ax.set_ylim(148, 204)
    add_significance_bracket(ax, 1.0, 2.0, 194.0, "***")
    add_significance_bracket(ax, 2.0, 3.0, 199.0, "**")
    ax.set_xlabel("Genotype")
    ax.set_ylabel("Height (cm)")
    add_panel_label(ax, "D")

    out_prefix = os.path.join(out_dir, "origin_demo_composite")
    return save_publication_figure(fig, out_prefix, formats=("png", "svg", "pdf", "tiff"), dpi=300)


if __name__ == "__main__":
    out_folder = os.path.dirname(os.path.abspath(__file__))
    files = make_demo_composite(out_folder)
    for f in files:
        print("Generated:", f, os.path.getsize(f), "bytes")
