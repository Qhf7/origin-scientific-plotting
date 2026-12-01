# Chart Taxonomy & Formatting Rules (*Origin 学术图表*, Ch. 4–7 & 9)

<sub>📎 <b>Origin Scientific Plotting</b> · <a href="../README.md">README</a> · <a href="../SKILL.md">SKILL.md</a> · <a href="format_and_journal_specs.md">排版规范</a> · <a href="color_palettes.md">配色</a> · <a href="chart_catalog.md">图表</a></sub>

Chart-by-chapter details on **axes, legends, annotations and color mapping** for relationship, comparison, composition, distribution and statistical charts — Chapters 4–7 and 9.

## Chapter 4: Relationship Charts (`关系型图表`)
1. **Scatter & Rug Scatter (`4.1.1`)**:
   - Hollow or semi-transparent circles (`○`, `alpha=0.50`), darker edge + lighter fill (`同色系搭配`).
   - Add rug ticks on Top & Right axes (`轴须`) rather than Bottom & Left so tick labels remain uncluttered.
   - Highlight key/outlier point with `alpha=1.0`, red edge/fill, and `(X, Y)` callout with leader line.
2. **Central-Axis Scatter (`4.1.2`)**:
   - Keep outer box frame; draw horizontal/vertical axes through `(0, 0)` or `(mean_x, mean_y)` behind data (`zorder=1`).
3. **Grouped Scatter (`4.1.3`)**:
   - Use `bold1` or `color4line` with hollow/tinted markers (`alpha=0.50`) and bordered top-right legend.
4. **Volcano Plot (`4.1.4`)**:
   - Axes: `log₂(Fold Change)` (X) vs. `−log₁₀(P-value)` (Y).
   - Aspect ratio: ~`2:3` or `3:4` (tall/narrow, p. 117).
   - Threshold reference lines: `x = ±1` and `y = −log₁₀(0.05) ≈ 1.301`, thin dashed gray/black.
   - Palette: `bold1` volcano (`Up=#CD3337`, `Down=#326E3B`, `No diff=#999694`), `alpha=0.50`; label top genes with `alpha=1.0` and non-overlapping text/leader lines.
5. **Nine-Quadrant Plot (`4.1.5`)**:
   - `log₂FC(Transcript)` vs. `log₂FC(Protein)` with 4 threshold lines forming 9 quadrants; merge concordant/discordant quadrant pairs by color.
6. **Bubble Plot (`4.1.8`)**:
   - Sort categories along Y-axis in ascending order of importance so the top category sits at the top of the plot.
   - Show `< 20` items; map color to `P.adjust` (`viridis_r` with 3–4 tick levels on right colorbar) and bubble area to `Count` (size legend placed cleanly below colorbar).
7. **Line, Line+Symbol & Waterfall (`4.1.12`–`4.1.19`)**:
   - Use `Line+Symbol` when points are sparse; switch to pure `Line` (`1.0–1.5 pt`) when points are dense (e.g., time series / spectra, Fig. 4-1-62b).
   - Use Y-offset stacked lines (`2D 瀑布图`) with direct curve labels when comparing multi-condition spectra (4.1.18).
8. **Area & Filled Area (`4.1.25`)**:
   - Translucent fill (`alpha=0.25–0.40`) under crisp `1.0 pt` solid curve.
9. **Contour & Annotated Heatmap (`4.1.27`–`4.1.28`)**:
   - Smooth levels (`32`+ levels for contours) with `viridis` or `RdBu_r`; include numerical cell labels on annotated heatmaps with automatic light/dark text contrast.

## Chapter 5: Comparison Charts (`比较型图表`)
1. **Cleveland Dot & Lollipop (`5.1.1`)**:
   - Ideal for ranked values (>8 categories) with cleaner ink-to-data ratio than bars; rotate long X-axis text `45°` or use horizontal layout.
2. **Bar / Column Charts (`5.1.5`)**:
   - Crisp `0.7–0.8 pt` dark border around filled bars (`width ~ 0.6–0.75`), Y-axis starting at `0` (unless using explicit non-zero baseline or broken axis `5.1.6`/`5.1.7`!).
   - **Broken-axis Bar (`5.1.6`)**: Break gap across tall outlier bars without cutting off shorter bars; clearly mark `//` break glyphs on axis & bars.
3. **Grouped & Stacked Bars (`5.2.1`–`5.2.3`)**:
   - Interleave gap between subgroups (`子组间距 15%`), use `paired` light/dark colors when encoding two nested dimensions (e.g., treatment outcome × sex), and group legend headers (`Male` / `Female`).
   - Normalize to `100%` for composition comparison across groups (`5.2.3`).

## Chapter 6: Composition Charts (`构成型图表`)
1. **Pie & Donut (`6.1`–`6.4`)**:
   - Start at 12 o'clock (`90°`) or 3 o'clock clockwise, thin `1.0 pt` white wedge borders (`边框颜色: 白`), `paired` or `candy` palette.
   - When labeling wedges directly (`数值 + 百分比 + 类别`), use leader lines (`指引线`) for offset labels and omit redundant legend.
2. **Radar (`6.11`) & Nightingale Rose (`5.1.10`)**:
   - Translucent polygon fill (`alpha=0.25–0.35`) with `1.2 pt` solid outline + markers at vertices.

## Chapter 7: Distribution & Statistical Charts (`分布型图表` & Ch. 9)
1. **Beeswarm / Column Scatter (`7.1.1`)**:
   - Display individual data points (`color4line` or `bold1`), horizontal jitter/swarm layout, optional mean±SD overlay.
2. **Box Plot & Box+Data (`7.1.2`–`7.1.3`)**:
   - Signature Origin box plot: **lighter tinted fill + darker same-hue border** (`同色系搭配`), thick median line, `1.5×IQR` whiskers with capped ends, optional mean marker (`□` or `×`), and adjacent jittered scatter + normal distribution curve (`箱体 + 散点 + 分布曲线`, Fig. 7-1-4c/d)!
3. **Interval Plot (`7.1.4`)**:
   - Mean point + `95% CI` error bar (`capped`), optional dashed connecting line across groups.
4. **Violin Plot (`7.1.7`)**:
   - Smooth KDE density envelope (`同色系` light fill + darker edge) with embedded mini box plot or median/IQR bar.
5. **Histogram + Distribution Curve (`7.2.1`–`7.2.6`)**:
   - Semi-transparent bars (`alpha=0.45–0.55`) with matching darker bar edges (`0.6 pt`) + fitted normal/KDE curve (`1.2 pt`) + optional bottom rug ticks (`轴须`, Fig. 7-2-2e) + summary stats inset (`mu`, `sigma`).
6. **Marginal Plot (`7.1.9`)** & **Ridgeline Plot (`7.1.10`)**:
   - Main scatter (with linear fit + `95%` confidence band) + top & right marginal histograms/KDE curves.
   - Ridgeline: stacked KDE curves mapped with `viridis_r` and optional quantile lines.
7. **ROC & Survival (`9.6`–`9.7`)**:
   - ROC curve (`1.2–1.5 pt` step/smooth line) + diagonal chance line (`y = x`, dashed gray) + `AUC` & `95% CI` annotation box inside lower-right.
   - Kaplan-Meier survival curve: stepped lines with censoring `+` ticks, shaded `95% CI` band, and log-rank `P`-value annotation.
