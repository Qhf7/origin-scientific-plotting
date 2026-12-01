---
name: origin-scientific-plotting
description: >-
  Creates publication-grade scientific figures, data visualizations, and
  multi-panel journal layouts strictly following the formatting standards,
  visual hierarchy, and color schemes from "Origin 学术图表" (Zhang Min, 2025).
  Use this skill whenever the user asks to draw scientific charts, plot
  experimental or statistical data, format figures for academic journals
  (Cell, Nature, Science, PNAS, Lancet, etc.), or style matplotlib/seaborn
  charts in OriginLab publication style.
  中文触发：科研绘图、学术图表、期刊配图、论文插图、Origin 风格、
  散点图 / 柱状图 / 箱线图 / 火山图 / 热图、显著性标注、投稿级导出。
---

# Origin Scientific Plotting (`Origin 学术图表` Standard)

<sub>📎 <a href="README.md">README</a> · <a href="references/format_and_journal_specs.md">排版规范</a> · <a href="references/color_palettes.md">配色</a> · <a href="references/chart_catalog.md">图表图谱</a> · <a href="scripts/origin_style.py">样式引擎</a></sub>

This skill enforces the exact plotting formats, typography, axis/tick styling,
color palettes, and export specifications defined in *Origin 学术图表* (张敏, 2025).

## Core Workflow

Follow these steps whenever generating any scientific figure:

1. **Determine Physical Dimensions & Layout**
   - Pick target journal column width in millimeters (see [format_and_journal_specs.md](./references/format_and_journal_specs.md)):
     - Single column: `85 mm` (Cell) or `89 mm` (Nature)
     - 1.5 column: `114 mm`
     - Double column: `174 mm` (Cell) / `172–178 mm` (PNAS / general)
     - A4 Word thesis max width: `146.4 mm`
     - Sub-panel inside a 2-column-per-row composite (e.g. 2×2 in 1.5-col): `57 mm`
   - Never arbitrarily resize finished figures in Word/PPT (`固定缩放因子 = 1`, `100%`). Always generate at the exact physical width so font sizes are true-to-print (`所见即所得`).

2. **Select Chart Type & Data Representation**
   - Consult [chart_catalog.md](./references/chart_catalog.md) to pick the right chart family (Relationship, Comparison, Composition, Distribution) and chart-specific formatting (e.g., 50% alpha for overlapping scatter, 2:3 aspect ratio for volcano plots, box + jittered data for small-sample distributions, sorted Y categories + color bar + size legend for bubble plots).

3. **Apply Origin Style & Book Color Palettes**
   - Always import and use [origin_style.py](./scripts/origin_style.py) instead of writing raw matplotlib defaults.
   - Choose a palette from [color_palettes.md](./references/color_palettes.md):
     - `color4line` (Default Origin 2025 line/symbol/box palette)
     - `bold1` (High-contrast grouped scatter & volcano plots)
     - `lancet` (`ggsci` Lancet 9-color journal palette)
     - `paired` (Light/dark paired subgroup palette for grouped/stacked bars & pie)
     - `candy` (Categorical comparison bars)
     - `viridis` / `viridis_r` / `custom_polar` / `coolwarm` (Continuous colormaps; reverse `viridis_r` for P-values so smaller P is darker)
   - Apply the **同色系搭配** (same-hue edge + lighter tint fill) principle whenever drawing hollow/filled markers, boxes, histograms, or bars.

4. **Format Axes, Ticks, Legends & Annotations**
   - **Axes & Frame** (`origin-box` default): Closed 4-sided black border (`0.75 pt`), **inward major and minor ticks** (`朝内`) on Bottom & Left axes, and **tickless** Top & Right axis lines (`无` — or optionally inward ticks on all 4 sides for dense heatmaps/multi-panel spectra).
   - **Fonts**: `Arial` or `Helvetica` (sans-serif default; `Times New Roman` when requested). Standard figure text: ticks `7–8 pt`, axis labels `8–9 pt`, legend `7–8 pt`, panel letters `10 pt` bold uppercase (`A`, `B`, `C`). Compact sub-panels (`<= 60 mm` wide): ticks `5 pt`, axis labels `6 pt`.
   - **Line Weights**: `0.5–1.5 pt` (`1.0 pt` recommended primary curve/stroke; `0.5–0.75 pt` frame, ticks, error bars, reference lines).
   - **Legends & Annotations**: Thin-bordered white legend box (`0.6 pt` black edge, no shadow) or clean borderless legend; add significance brackets (`*`, `**`, `***`, `ns`) with extra Y headroom, dashed reference lines (`参照线`), and leader-line point callouts where appropriate.

5. **Export & Visual Verification**
   - Call `save_publication_figure()` from [origin_style.py](./scripts/origin_style.py) to export:
     - **Vector**: `SVG` (preferred for editing) and `PDF` with embedded fonts (`fonttype=42`).
     - **Raster**: `TIFF` with **LZW compression** (`300 dpi` color/halftone, `600 dpi` combination figures, `1000 dpi` monochrome line art) + `PNG` preview.
   - Always inspect the rendered output image via `read_file` before finishing to verify zero label clipping, no overlapping text, correct inward ticks, and faithful palette rendering.

## Environment & Dependencies

- Python `>= 3.10` with `matplotlib >= 3.6`, `numpy >= 1.21`, `pillow >= 9.0` (see [requirements.txt](./requirements.txt)).
- If the runtime sandbox does not have them yet, install once before plotting:

  ```bash
  pip install -r requirements.txt
  ```

- The style engine resolves fonts with a fallback stack (`Arial → Helvetica → Helvetica Neue → DejaVu Sans`; CJK: `PingFang SC → Hiragino Sans GB → Noto Sans SC`). On a minimal Linux container without Arial, install `fonts-liberation` or pass `font="DejaVu Sans"` — sizes stay true because figures are created at the final physical width.
- No network access is required at plot time; `scripts/origin_style.py` only depends on the three packages above.
