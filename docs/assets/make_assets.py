#!/usr/bin/env python3
"""
make_assets.py — Builds the visual assets used by README.md

    docs/assets/banner.png            仓库头图（配色条 + 规格卡）
    docs/assets/palette-board.png     离散/连续配色板（同色系深浅对照）
    docs/assets/style-comparison.png  matplotlib 默认 vs origin_style 对比

Run:  python3 docs/assets/make_assets.py
"""

import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import origin_style as osl  # noqa: E402

DPI = 200
PX_PER_PT = DPI / 72.0

INK = "#1B1919"
INK_SOFT = "#515151"
INK_MUTED = "#8C8C8C"
HAIRLINE = "#E4E4E4"


def _font(candidates, fallback="DejaVu Sans"):
    available = {f.name for f in fm.fontManager.ttflist}
    for name in candidates:
        if name in available:
            return fm.FontProperties(family=name)
    return fm.FontProperties(family=fallback)


CJK = _font(["PingFang SC", "Hiragino Sans GB", "Source Han Sans SC", "Arial Unicode MS", "Heiti SC"])
LATIN = _font(["Helvetica Neue", "Helvetica", "Arial"])


def _canvas(width_px, height_px):
    fig = plt.figure(figsize=(width_px / DPI, height_px / DPI), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width_px)
    ax.set_ylim(0, height_px)
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), width_px, height_px, facecolor="white", edgecolor="none", zorder=0))
    return fig, ax


def _luminance(hex_color):
    r, g, b = (int(hex_color.lstrip("#")[i : i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _ink_on(hex_color):
    return "#FFFFFF" if _luminance(hex_color) < 0.55 else "#1B1919"


# --------------------------------------------------------------------------- #
# 1. Banner
# --------------------------------------------------------------------------- #
def make_banner(path):
    width, height = 1800, 420
    fig, ax = _canvas(width, height)

    strip = osl.PALETTES["color4line"]
    cell = width / len(strip)
    for i, color in enumerate(strip):
        ax.add_patch(Rectangle((i * cell, 0), cell + 1, 16, facecolor=color, edgecolor="none"))

    margin = 90
    ax.text(margin + 2, 352, "O R I G I N L A B   2 0 2 5   ·   P U B L I C A T I O N   F I G U R E   S K I L L",
            fontsize=8.2, color=INK_MUTED, fontproperties=LATIN, va="baseline")

    title = ax.text(margin - 4, 262, "Origin Scientific Plotting",
                    fontsize=36, color=INK, fontproperties=LATIN, fontweight="bold", va="baseline")

    ax.text(margin, 202, "《Origin 学术图表》科研绘图技能 · 配色、排版与投稿级导出",
            fontsize=13.5, color=INK_SOFT, fontproperties=CJK, va="baseline")

    pills = ["Cell 85 / 114 / 174 mm", "Nature 89 / 183 mm",
             "Color4Line · Bold1 · Lancet", "SVG · PDF · TIFF (LZW)"]
    texts = [
        ax.text(0, 140, label, fontsize=8.8, color=INK_SOFT, fontproperties=LATIN, va="center")
        for label in pills
    ]
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    cursor = margin
    for text in texts:
        w = text.get_window_extent(renderer).width + 42
        text.set_position((cursor + 21, 140))
        ax.add_patch(Rectangle((cursor, 116), w, 48, facecolor="#F6F5F3", edgecolor="#E6E3DE",
                               lw=0.7, zorder=1))
        text.set_zorder(2)
        cursor += w + 18

    fig.savefig(path, dpi=DPI, facecolor="white")
    plt.close(fig)


# --------------------------------------------------------------------------- #
# 2. Palette board
# --------------------------------------------------------------------------- #
def make_palette_board(path):
    width, height = 1800, 940
    fig, ax = _canvas(width, height)

    margin = 70
    usable = width - 2 * margin

    ax.text(margin, 868, "Color System", fontsize=21, color=INK, fontproperties=LATIN,
            fontweight="bold", va="baseline")
    ax.text(margin, 830, "《Origin 学术图表》第 4–8 章 · 逐色提取的离散色板与同色系浅色衍生色",
            fontsize=9.6, color=INK_SOFT, fontproperties=CJK, va="baseline")
    ax.text(width - margin, 830, "上排：基色      下排：50% 浅色衍生（同色系填充）",
            fontsize=8.2, color=INK_MUTED, fontproperties=CJK, va="baseline", ha="right")
    ax.plot([margin, width - margin], [796, 796], color=HAIRLINE, lw=0.8)

    sections = [
        ("color4line", "Origin 2025 默认 12 色 · 线条 / 符号 / 箱体", "4.1.1 · 7.1.1 · 8.2.1"),
        ("bold1", "分组散点与火山图 9 色", "4.1.3 · 4.1.4"),
        ("lancet", "ggsci · Lancet 期刊配色 9 色", "8.3.1"),
        ("paired", "深浅配对的分组子集 · 12 色", "5.2.3 · 6.1"),
        ("candy", "高饱和分类配色 7 色", "4.1.16 · 6.15"),
    ]

    chip_h = 36
    tint_h = 8
    gap = 7
    y_top = 770

    labels = []
    for name, note, ref in sections:
        name_text = ax.text(0, 0, name, fontsize=10.5, color=INK, fontproperties=LATIN,
                            fontweight="bold", va="baseline")
        note_text = ax.text(0, 0, note, fontsize=8.4, color=INK_SOFT, fontproperties=CJK,
                            va="baseline")
        labels.append((name_text, note_text, ref))

    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()

    for (name_text, note_text, ref), (name, note, _) in zip(labels, sections):
        colors = osl.PALETTES[name]
        n = len(colors)
        chip_w = (usable - (n - 1) * gap) / n
        tinted = name in osl.DERIVED_TINTS
        tints = osl.DERIVED_TINTS.get(name, [])

        chip_top = y_top - 34
        name_text.set_position((margin, y_top - 12))
        name_w = name_text.get_window_extent(renderer).width
        note_text.set_position((margin + name_w + 14, y_top - 12))
        ax.text(width - margin, y_top - 12, ref, fontsize=7.6, color=INK_MUTED,
                fontproperties=LATIN, va="baseline", ha="right")

        for i, color in enumerate(colors):
            x = margin + i * (chip_w + gap)
            ax.add_patch(Rectangle((x, chip_top - chip_h), chip_w, chip_h, facecolor=color,
                                   edgecolor="#D9D9D9", lw=0.5))
            ax.text(x + chip_w / 2, chip_top - chip_h / 2 - 3.5, color.upper(),
                    fontsize=7.0, color=_ink_on(color), fontproperties=LATIN,
                    ha="center", va="baseline")
            if tinted and i < len(tints):
                ax.add_patch(Rectangle((x, chip_top - chip_h - 3 - tint_h), chip_w, tint_h,
                                       facecolor=tints[i], edgecolor="none"))

        y_top -= 100 if tinted else 88

    # continuous colormaps
    ax.text(margin, 248, "Continuous colormaps", fontsize=10.5, color=INK,
            fontproperties=LATIN, fontweight="bold", va="baseline")
    ax.text(margin + 372, 248, "连续映射 · 气泡图 / 热图 / 脊线图", fontsize=8.4,
            color=INK_SOFT, fontproperties=CJK, va="baseline")

    maps = [
        ("viridis", "连续变量默认", osl.get_colormap("viridis")),
        ("viridis_r", "P.adjust：越小越深", osl.get_colormap("viridis_r")),
        ("custom_polar", "#F44340 → #DF44EF → #5B46EC", osl.get_colormap("custom_polar")),
        ("watermelon", "#2E8B57 → #FFFFCC → #E34234", osl.get_colormap("watermelon")),
    ]
    bar_w = (usable - 3 * 22) / 4
    for i, (name, note, cmap) in enumerate(maps):
        x = margin + i * (bar_w + 22)
        ax.text(x, 214, name, fontsize=8.6, color=INK, fontproperties=LATIN, va="baseline")
        ax.text(x, 194, note, fontsize=7.4, color=INK_MUTED, fontproperties=CJK, va="baseline")
        grad = np.linspace(0, 1, 512).reshape(1, -1)
        ax.imshow(grad, extent=[x, x + bar_w, 146, 176], aspect="auto", cmap=cmap,
                  interpolation="bilinear", zorder=2)
        ax.add_patch(Rectangle((x, 146), bar_w, 30, facecolor="none", edgecolor="#D9D9D9", lw=0.5))

    ax.plot([margin, width - margin], [116, 116], color=HAIRLINE, lw=0.8)
    ax.text(margin, 84,
            "同色系搭配（4.1.1）：饱和色描边 + 浅色填充；重叠数据 alpha = 0.50。灰阶填充须相差 ≥ 20%，且落在 10%–80% 灰区。",
            fontsize=9.0, color=INK_SOFT, fontproperties=CJK, va="baseline")
    ax.text(width - margin, 36, "github.com/Qhf7/origin-scientific-plotting", fontsize=7.6,
            color=INK_MUTED, fontproperties=LATIN, va="baseline", ha="right")

    fig.savefig(path, dpi=DPI, facecolor="white")
    plt.close(fig)


# --------------------------------------------------------------------------- #
# 3. Default vs origin_style comparison
# --------------------------------------------------------------------------- #
CATS = ["Control", "Low", "Medium", "High"]
MEANS_A = np.array([12.4, 15.8, 21.3, 27.6])
ERR_A = np.array([1.2, 1.5, 1.8, 2.1])
MEANS_B = np.array([11.9, 13.6, 16.4, 19.2])
ERR_B = np.array([1.1, 1.3, 1.5, 1.7])


def _default_panel(path):
    plt.rcdefaults()
    fig, ax = plt.subplots(figsize=(3.55, 2.95), dpi=DPI)
    x = np.arange(len(CATS))
    bw = 0.36
    ax.bar(x - bw / 2, MEANS_A, width=bw, yerr=ERR_A, label="Group I",
           color=plt.rcParams["axes.prop_cycle"].by_key()["color"][0])
    ax.bar(x + bw / 2, MEANS_B, width=bw, yerr=ERR_B, label="Group II",
           color=plt.rcParams["axes.prop_cycle"].by_key()["color"][1])
    ax.set_xticks(x)
    ax.set_xticklabels(CATS)
    ax.set_ylim(0, 34)
    ax.set_xlabel("Treatment Dose")
    ax.set_ylabel("Response (a.u.)")
    ax.legend()
    ax.set_title("matplotlib 默认输出", fontsize=9, color="#666666", fontproperties=CJK, pad=6)
    fig.tight_layout(pad=0.4)
    fig.savefig(path, dpi=DPI, facecolor="white")
    plt.close(fig)


def _origin_panel(path):
    fig, ax = osl.create_origin_figure(
        width_mm="cell_1col", aspect=0.83, theme="origin-box", palette="lancet", font="Arial"
    )
    x = np.arange(len(CATS))
    bw = 0.34
    palette = osl.PALETTES["lancet"]
    for offset, means, errs, label, color in (
        (-bw / 2, MEANS_A, ERR_A, "Group I", palette[0]),
        (bw / 2, MEANS_B, ERR_B, "Group II", palette[1]),
    ):
        ax.bar(x + offset, means, width=bw, yerr=errs, capsize=2.4, color=color,
               edgecolor="#000000", linewidth=0.65, label=label,
               error_kw=dict(lw=0.7, capthick=0.7))
    ax.set_xticks(x)
    ax.set_xticklabels(CATS)
    ax.tick_params(axis="x", which="minor", length=0)
    ax.set_ylim(0, 36)
    osl.add_significance_bracket(ax, 2 - bw / 2, 2 + bw / 2, 25.0, "**")
    osl.add_significance_bracket(ax, 3 - bw / 2, 3 + bw / 2, 31.5, "***")
    ax.set_xlabel("Treatment Dose")
    ax.set_ylabel("Response (a.u.)")
    osl.style_legend(ax, loc="upper left")
    fig.suptitle("origin_style · 85 mm · Lancet", fontsize=7.6, color="#515151", y=0.985)
    fig.savefig(path, dpi=DPI, facecolor="white")
    plt.close(fig)


def make_comparison(path):
    left_path = os.path.join(HERE, "_default.png")
    right_path = os.path.join(HERE, "_origin.png")
    _default_panel(left_path)
    _origin_panel(right_path)

    left = Image.open(left_path).convert("RGB")
    right = Image.open(right_path).convert("RGB")
    target_h = 620
    left = left.resize((int(left.width * target_h / left.height), target_h), Image.LANCZOS)
    right = right.resize((int(right.width * target_h / right.height), target_h), Image.LANCZOS)

    pad, gap = 34, 62
    canvas = Image.new("RGB", (pad * 2 + left.width + gap + right.width, target_h + pad * 2), "white")
    canvas.paste(left, (pad, pad))
    canvas.paste(right, (pad + left.width + gap, pad))
    canvas.save(path, optimize=True)

    for tmp in (left_path, right_path):
        os.remove(tmp)


if __name__ == "__main__":
    make_banner(os.path.join(HERE, "banner.png"))
    make_palette_board(os.path.join(HERE, "palette-board.png"))
    make_comparison(os.path.join(HERE, "style-comparison.png"))
    for name in ("banner.png", "palette-board.png", "style-comparison.png"):
        p = os.path.join(HERE, name)
        print(f"wrote {p}  ({os.path.getsize(p) / 1024:.0f} KB)")
