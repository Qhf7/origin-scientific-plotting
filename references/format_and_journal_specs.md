# Formatting & Journal Specifications (*Origin 学术图表*, Ch. 1, 3.5, 8)

<sub>📎 <b>Origin Scientific Plotting</b> · <a href="../README.md">README</a> · <a href="../SKILL.md">SKILL.md</a> · <a href="format_and_journal_specs.md">排版规范</a> · <a href="color_palettes.md">配色</a> · <a href="chart_catalog.md">图表</a></sub>

Seven parts: **physical dimensions & layout, typography, line weights, axes & ticks, legends & significance, export & compression, and the three-line table** — from Chapters 1, 3.5 and 8.

> [!IMPORTANT]
> 始终遵循 **“固定缩放因子 = 1（100%）”** 原则：按目标期刊栏宽（mm）直接出图，确保图中的 `pt` 字号与印刷/Word 排版完全一致，切勿在排版软件中二次缩放。

## 1. Physical Dimensions & Layout (`1.2`, `1.4.2`, `8.5.2`, `8.5.4`)

| Layout Type | Cell Press | Nature | PNAS / General | A4 Word Document |
| :--- | :--- | :--- | :--- | :--- |
| Single column (1 col) | `85 mm` | `89 mm` | `85–90 mm` | — |
| 1.5 column | `114 mm` | `120–136 mm` | `114 mm` | — |
| Double column (2 col) | `174 mm` | `183 mm` | `172–178 mm` | `146.4 mm` max (210 − 2×31.8 mm) |
| Three-column preview | `55 mm` | — | — | — |
| Maximum page height | `279.4 mm` (Letter 8.5×11 in) | `247 mm` | `225 mm` (PNAS) | — |

- **Sub-panel Calculation (`8.5.2`)**:
  - For a `2×2` grid inside a `114 mm` (1.5-column) figure: each sub-panel width `<= 57 mm`.
  - Margin padding (`边框宽度`): `2%` for composite sub-panels; `5%` for standalone figures.
  - Maintain `固定缩放因子 = 1` (`100%`) so font sizes match Word/journal print dimensions (`所见即所得`).
- **Panel Labels**:
  - Uppercase letters `A`, `B`, `C`... (Cell Press standard) at top-left (`左上外` or `左上内`), bold sans-serif (`Arial`/`Helvetica`).
  - Alternative lowercase `(a)`, `(b)`, `(c)` when matching textbook/Chinese thesis conventions.

## 2. Typography (`1.2`, `1.3`, `1.4.2`, `8.5.2`)

- **Primary Font Family**: `Arial` or `Helvetica` (sans-serif, Origin default & Cell/Nature standard).
- **Alternative Font Family**: `Times New Roman` (when required by specific journals or Chinese/English theses, e.g., Sec. 8.5.2 / 8.5.4).
- **Chinese Font Fallback**: `PingFang SC` / `Heiti SC` / `SimHei` / `STSong` paired with `Arial` or `Times New Roman` for Latin text and numerals.
- **Font Size Tiers**:
  - **General range**: `4.5–12 pt` (recommended `8 pt` baseline for single/double-column figures).
  - **Standard figure (`>= 80 mm` wide)**:
    - Axis tick labels: `7–8 pt`
    - Axis titles: `8–9 pt` (with unit in parentheses, e.g., `Height (cm)`, `Wavelength (nm)`, `log₂(Fold Change)`)
    - Legend & data labels: `7–8 pt`
    - Panel letters (`A`, `B`, `C`): `10–11 pt` bold
  - **Compact multi-panel sub-figure (`~50–60 mm` wide, Sec. 8.5.2)**:
    - Axis tick labels: `5–6 pt`
    - Axis titles: `6–7 pt`
    - Panel letters: `8–9 pt` bold

## 3. Line Weights & Strokes (`1.2`, `1.4.2`, `4.1.1`)

- **Allowed range**: `0.25–1.5 pt` (Cell Press minimum `0.35 pt`, primary strokes `>= 0.5 pt`).
- **Recommended weights**:
  - Primary data lines / curves: `1.0–1.5 pt` (`1.0 pt` standard)
  - Axes & closed box frame: `0.75 pt` (`#000000` or `#1B1919`)
  - Major ticks: `0.75 pt`, length `3.5–4.5 pt`, **inward (`朝内`)**
  - Minor ticks: `0.55 pt`, length `2.0–2.5 pt`, **inward (`朝内`)**
  - Marker edge / bar border / box outline / error bars: `0.6–0.8 pt`
  - Gridlines (when enabled): `0.4–0.5 pt`, subtle gray or dashed
  - Reference lines (`参照线`): `0.75–1.0 pt`, dashed or solid

## 4. Axis, Frame & Tick Conventions (`3.5.2`, `4.1.1`–`4.1.5`)

- **`origin-box` (Default Origin Academic Style, Fig. 4-1-4d/i, 4-1-22)**:
  - Display all 4 spines (`Top`, `Bottom`, `Left`, `Right`) forming a crisp black box.
  - **Bottom & Left**: show major and minor ticks pointing **inward** (`direction='in'`), with tick labels.
  - **Top & Right**: display axis lines **without ticks** (`无`) by default (or inward ticks without labels when matching Origin's dual-panel/spectral style, e.g., Fig. 8-2-1).
- **`origin-open` (Clean L-Frame, Fig. 4-1-2b, 5-1-2)**:
  - Display only Bottom and Left spines; hide Top and Right spines; inward major & minor ticks.
- **`origin-central` (Centered Axes, Fig. 4-1-14b, 4.1.2)**:
  - Closed outer frame (`图层框架`) + internal cross axes positioned at `(0, 0)` or `(mean_x, mean_y)` rendered **behind** data (`zorder` lower than markers, `取消勾选数据在坐标轴前面`).
- **`ggplot2-gray` / `seaborn-grid` (Sec. 8.3.3, 8.4.3)**:
  - Soft gray plot background (`#EBEBEB` or `#EAEAF2`) with crisp white major/minor gridlines (`#FFFFFF`) and dark gray/hidden outer spines.
- **Tick Formatting (`4.1.19`, `5.1.1`)**:
  - Rotate dense categorical X tick labels by `45°` (right-aligned) to prevent overlap (Fig. 5-1-2b).
  - Rescale large magnitudes (e.g., `除以因子 10^9` or `10^3`) into axis units or clean scientific notation instead of long strings of zeros.

## 5. Legends, Callouts & Significance (`3.5.2`, `4.1.1`, `4.1.4`)

- **Legend**: Placed in upper-right or upper-left whitespace inside the axes (or outside right for colorbars + size legends in Bubble plots). Origin classic legend uses a `0.6 pt` solid black border on a white background (`framealpha=1.0`, `fancybox=False`).
- **Significance Brackets (`添加星号括号`, Fig. 3-5-4)**: Add Y-axis upper headroom (`+15–25%`), draw flat/capped brackets above compared groups, label with `*` (`p < 0.05`), `**` (`p < 0.01`), `***` (`p < 0.001`), or `ns`.
- **Point Callouts (`标注`, Fig. 4-1-4h, 4-1-29)**: Highlight key points with `0%` transparency red/accent color and thin leader line (`指引线`) pointing to `(X, Y)` or identifier label.

## 6. Export, Color Mode, Resolution & Compression (`1.2`, `1.4.3`–`1.4.7`, `8.5.2`)

- **Color Mode**: `RGB` for all digital/online and standard journal submissions (`CMYK` only if specifically required for print cover artwork).
- **Preferred Formats**:
  - **Vector (preferred for data graphics)**: `SVG` (easiest to edit in Illustrator) and `PDF` (embed fonts via `pdf.fonttype = 42`).
  - **Raster**: `TIFF` with **LZW lossless compression** (reduces size from ~25–40 MB to ~1–2 MB without quality loss, Fig. 1-4-15). `PNG` for fast preview.
- **Resolution (DPI)**:
  - Color / halftone figures: `>= 300 dpi`
  - Combination figures (line + halftone/color): `>= 500–600 dpi` (`600 dpi` default)
  - Pure monochrome line art: `1000 dpi`
- **File Size Targets**: Peer-review PDF `< 3 MB`; final production figure `< 20 MB`.

## 7. Academic Three-Line Table (`三线表`, `1.1` Fig. 1-1-2)

When generating summary tables alongside figures:
- **Structure**: Table number + Title **above** table (`Table 1 | ...`), Note (`表注`) **below** table.
- **Borders**: Only 3 horizontal lines — thick top & bottom rules (`1.5 pt`) and thin header separator rule (`0.75 pt`); **no vertical lines or diagonal lines** (optional horizontal sub-rules only for multi-level headers).
