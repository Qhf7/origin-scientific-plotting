# Color Palettes & Matching Rules (*Origin 学术图表*)

<sub>📎 <b>Origin Scientific Plotting</b> · <a href="../README.md">README</a> · <a href="../SKILL.md">SKILL.md</a> · <a href="format_and_journal_specs.md">排版规范</a> · <a href="color_palettes.md">配色</a> · <a href="chart_catalog.md">图表</a></sub>

Exact HEX values for **five discrete palettes**, their same-hue light tints, continuous colormap directions and pairing rules — Chapters 4, 5, 6 and 8.

All palettes below are extracted directly from *Origin 学术图表* (Chapters 4, 5, 6, 7, 8).

![Origin Palettes and Themes Showcase](../examples/origin_palettes_showcase.png)

## 1. Core Color Rules

1. **Same-Hue Pairing (`同色系搭配`, Sec. 4.1.1 & 4.1.3)**:
   - Use the saturated **base color** for symbol edges (`边缘颜色`), box borders, histogram borders, and line strokes.
   - Use the **derived lighter tint** (~45–60% blended toward white, or 2nd derived row in Origin) for symbol interiors (`填充色`), box fills, violin fills, and histogram bars.
2. **Overlap Transparency (`透明度 50%`, Sec. 4.1.1, 4.1.3, 4.1.4)**:
   - Set `alpha = 0.50` on dense scatter plots and histograms so overlapping points/bars darken naturally to indicate density. Highlighted callout points use `alpha = 1.0`.
3. **Grayscale Contrast (`1.2` Cell Press Rule)**:
   - Gray fills must differ by **at least 20%** from adjacent gray fills, and stay within **10%–80% gray** (never near-white or near-black).
4. **Semantic Temperature (`4.1.4`, `4.1.10`)**:
   - Volcano / differential plots: Warm (red) = upregulated / higher; Cool (green or blue) = downregulated / lower; Neutral gray = non-significant (`No diff`).
   - P-value colormaps: Reverse `Viridis` (`viridis_r`) so smaller (more significant) P-values appear darker/stronger.
   - Prefer perceptually uniform colormaps (`Viridis`) over `Rainbow` in modern publications (`4.1.27`, p. 164).

---

## 2. Discrete Palettes (Exact HEX)

### A. `color4line` — Origin 2025 Default (`4.1.1`, `4.1.10`, `7.1.1`, `7.2.2`, `8.2.1`)
- **Base (12 colors)**:
  `['#515151', '#F14040', '#1A6FDF', '#37AD6B', '#B177DE', '#CC9900', '#00CBCC', '#7D4E4E', '#8E8E00', '#FB6501', '#6699CC', '#6FB802']`
- **Derived Light Tints (50% tint, for同色系搭配 fills)**:
  `['#A8A8A8', '#F89F9F', '#8CB7EF', '#9BD6B5', '#D8BBEE', '#E5CC7F', '#7FE5E5', '#BEA6A6', '#C6C67F', '#FDB27F', '#B2CCE5', '#B7DB80']`
- *Book usage*:
  - Single-series scatter (`4.1.1`): index 2 Royal Blue (`#1A6FDF` edge + `#8CB7EF` fill, `alpha=0.5`).
  - Default multi-series line/box/histogram (`7.1.1`, `7.2.2`, `8.2.1`): starts at `#515151`, `#F14040`, `#1A6FDF`, `#37AD6B`...

### B. `bold1` — High-Contrast Grouped Scatter & Volcano (`4.1.3`, `4.1.4`, `4.2.9`)
- **Base (9 colors, Fig. 4-1-20a)**:
  `['#CD3337', '#34548D', '#326E3B', '#773771', '#F8653E', '#FAE962', '#843D3B', '#F97CA4', '#999694']`
- **Derived Light Tints (Row 1 lightest, Fig. 4-1-20a)**:
  `['#F3B8AB', '#CBD4E0', '#C9DBB8', '#EDD1E1', '#FDDDAC', '#FEFBBA', '#F7D1B1', '#FDD6E2', '#EFE9DF']`
- **Volcano Reordered Preset (`4.1.4`, Fig. 4-1-26c)**:
  - `Down`: `#326E3B`
  - `Up`: `#CD3337`
  - `No diff`: `#999694`

### C. `lancet` — Lancet Journal Palette (`ggsci`, `8.3.1` Fig. 8-3-2b)
- **9 colors (exact HEX from Fig. 8-3-2b)**:
  `['#00468B', '#ED0000', '#42B540', '#0099B4', '#925E9F', '#FDAF91', '#AD002A', '#ADB6B6', '#1B1919']`
- **Derived Light Tints (50% tint)**:
  `['#80A3C5', '#F68080', '#A1DAA0', '#80CCD9', '#C9AFCE', '#FED7C8', '#D68095', '#D6DBDB', '#8D8C8C']`

### D. `paired` — Paired Light/Dark Subgroup Palette (`5.2.3` Fig. 5-2-13a, `6.1`)
- **Light variants (6 colors)**:
  `['#97D7F2', '#EAA5C2', '#B3D49D', '#EDC194', '#BDBEDC', '#F6EDAA']`
- **Dark variants (6 colors)**:
  `['#67AEE3', '#DC4959', '#35B257', '#F09137', '#626FB3', '#F9E753']`
- **Interleaved Paired Sequence (12 colors)**:
  `['#97D7F2', '#67AEE3', '#EAA5C2', '#DC4959', '#B3D49D', '#35B257', '#EDC194', '#F09137', '#BDBEDC', '#626FB3', '#F6EDAA', '#F9E753']`
- *Book usage*: Grouped stacked bars (`5.2.3`) where color hue encodes outcome category and light vs. dark shade encodes subgroup (e.g., Male vs. Female).

### E. `candy` — High-Saturation Categorical Palette (`4.1.16`, `6.15` Fig. 6-15-4)
- **7 colors**:
  `['#E4302F', '#30315F', '#F5A433', '#377D43', '#3E3469', '#8E7F82', '#F5524F']`

---

## 3. Continuous Colormaps (`4.1.8`, `4.1.10`, `4.1.27`, `4.1.28`, `7.1.10`)

- **`viridis` / `viridis_r`**: Recommended default continuous colormap (bubble plots, ridgeline plots, heatmaps, density). Use `viridis_r` when small values (e.g., `P.adjust`) should be emphasized in dark purple/blue and large values in yellow.
- **`custom_polar`**: 3-stop smooth gradient `['#F44340', '#DF44EF', '#5B46EC']` (Sec. 4.1.10 Fig. 4-1-53b).
- **`red_blue_div`** (`coolwarm` / `RdBu_r`): Diverging colormap for correlation matrices, centered heatmaps, and signed fold-change maps.
- **`watermelon`** (`['#2E8B57', '#FFFFCC', '#E34234']`): Diverging green-cream-red palette (Sec. 4.1.32).
- **`rainbow_balanced`**: Available for legacy contour plots (`4.1.7`, `4.1.27`), though `viridis` is preferred.
