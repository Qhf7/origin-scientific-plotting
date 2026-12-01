<div align="center">

# 📊 Origin Scientific Plotting

**基于《Origin 学术图表》（张敏 编著，2025）打造的科研绘图 Agent Skill 与 Python 出版级样式引擎**

[![OriginLab Standard](https://img.shields.io/badge/Standard-Origin_2025-1A6FDF?style=flat-square)](./SKILL.md)
[![Python](https://img.shields.io/badge/Python-3.10%2B-37AD6B?style=flat-square&logo=python&logoColor=white)](./scripts/origin_style.py)
[![Matplotlib](https://img.shields.io/badge/Backend-Matplotlib_%2B_Pillow-515151?style=flat-square)](./scripts/origin_style.py)
[![Antigravity Skill](https://img.shields.io/badge/Antigravity-Skill_Ready-00468B?style=flat-square)](./SKILL.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-CD3337?style=flat-square)](./LICENSE)

[快速开始](#-快速开始) • [配色与主题](#-配色与主题体系) • [期刊尺寸与规范](#-期刊尺寸与排版规范) • [图表图谱](#-支持图表图谱) • [API 速查](#-api-速查)

<br/>

<img src="./examples/origin_demo_composite.png" alt="Origin Scientific Plotting Demo Composite" width="88%"/>

*▲ `174 mm`（Cell 双栏标准宽度）2×2 科研组合图示例：Grouped Scatter（Bold1 同色系 + 50% 透明叠加）、Volcano Plot（重排 Bold1 + 阈值参照线）、Grouped Bar（Lancet 配色 + 星号显著性括号）与 Box + Jittered Scatter（Color4Line 同色系填充）。*

</div>

---

> [!NOTE]
> 本项目严格提取并工程化还原《Origin 学术图表》第 1–9 章的核心制图规范：包括 **“所见即所得”期刊物理宽度**、**四边封闭边框与朝内主次刻度**、**同色系深浅搭配**、**精确离散/连续调色板**，以及符合投稿要求的 **字体嵌入矢量图（SVG/PDF）** 与 **LZW 无损压缩 RGB-TIFF**。

---

## ✨ 核心特性

| 维度 | 规范实现 | 对应原书章节 |
| :--- | :--- | :--- |
| 📐 **精确物理尺寸** | 内置 `Cell`（85 / 114 / 174 mm）、`Nature`（89 / 183 mm）、`PNAS`（178 mm）、A4 Word（146.4 mm）及 `57 mm` 子图宽度，锁定 `1:1` 缩放 | `1.2`、`1.4.2`、`8.5.2` |
| 🎨 **原书精确配色** | 像素级提取 `Color4Line`、`Bold1`、`Lancet (ggsci)`、`Paired Color`、`Candy` 离散色板与衍生浅色系，以及 `Viridis(_r)`、`Custom Polar`、`Watermelon` | `4.1`、`5.2`、`6.15`、`8.3.1` |
| 🖋️ **刊物级排版与线宽** | 默认 `Arial / Helvetica`（可选 `Times New Roman` 及 CJK 回退），标准 `7.5–9 pt` 与紧凑子图 `5.5–6.5 pt` 两档字号；`0.35–1.5 pt` 规范线宽 | `1.2`、`1.3`、`8.5.2` |
| 📏 **Origin 坐标轴与标注** | 支持 `origin-box`、`origin-open`、`origin-central`、`ggplot2-gray`、`seaborn-grid` 五套坐标轴主题；提供显著性星号括号、参照线分区与指引线标注 | `3.5.2`、`4.1.1–4.1.5`、`8.3.3` |
| 📦 **出版级多格式导出** | 一键导出嵌入字体 `SVG` / `PDF` 矢量图，以及 `300 / 600 / 1000 dpi` **RGB + LZW 压缩 TIFF** 与 `PNG` 预览图 | `1.4.3–1.4.7`、`8.5.2` |

---

## 🎨 配色与主题体系

<div align="center">
  <img src="./examples/origin_palettes_showcase.png" alt="Origin Palettes and Themes Showcase" width="92%"/>
</div>

- **同色系搭配原则（`4.1.1` / `4.1.3` / `7.1.2`）**：散点轮廓、箱线边框与柱状描边使用饱和基础色，内部填充使用同色系浅色衍生色（`derived_tint`）或 `alpha = 0.50` 半透明叠加，有效呈现数据重叠密度。
- **语义配色（`4.1.4` / `4.1.8`）**：火山图采用暖红上调（`#CD3337`）+ 冷绿下调（`#326E3B`）+ 中性灰无差异（`#999694`）；显著性 `P.adjust` 气泡图使用反转 `viridis_r`，数值越小颜色越深。
- 完整 HEX 数值与适用场景请参阅 [references/color_palettes.md](./references/color_palettes.md)。

---

## 🔄 绘图工作流

```mermaid
flowchart LR
    A["1. 确定期刊栏宽<br/>85 / 114 / 174 mm"] --> B["2. 匹配图表类型<br/>关系 / 比较 / 构成 / 分布"]
    B --> C["3. 套用 Origin 主题与配色<br/>origin_style.py"]
    C --> D["4. 添加统计学标注<br/>显著性括号 / 参照线 / 指引线"]
    D --> E["5. 出版级导出与质检<br/>SVG / PDF / LZW-TIFF + 视觉核验"]
```

---

## 🚀 快速开始

### 方式一：作为 Antigravity Agent Skill 安装

将本仓库克隆到项目的 `.agents/skills/` 目录（项目级生效）或 `~/.gemini/config/skills/` 目录（全局生效）：

```bash
# 全局安装（推荐，所有项目均可直接调用）
mkdir -p ~/.gemini/config/skills
git clone https://github.com/Qhf7/origin-scientific-plotting.git ~/.gemini/config/skills/origin-scientific-plotting
```

安装后，只需在对话中告诉 Agent 例如：
> “请使用 `origin-scientific-plotting` skill，按 Cell 单栏（85 mm）和 Lancet 配色绘制这组实验数据的柱状图与显著性标注，并导出 SVG 和 600 dpi TIFF。”

### 方式二：作为 Python 科研绘图库使用

依赖环境：`python >= 3.10`、`matplotlib`、`numpy`、`pillow`。

```python
import numpy as np
from scripts.origin_style import (
    PALETTES,
    create_origin_figure,
    add_significance_bracket,
    style_legend,
    save_publication_figure,
)

# 1. 按 Cell 单栏宽度 (85 mm) 创建 Origin 风格画布
fig, ax = create_origin_figure(
    width_mm="cell_1col",
    aspect=0.78,
    theme="origin-box",
    palette="lancet",
)

# 2. 绘制实验数据
x = np.arange(3)
means = [14.2, 22.8, 31.5]
stds = [1.4, 2.1, 2.6]
ax.bar(
    x, means, yerr=stds, width=0.52, capsize=3,
    color=PALETTES["lancet"][:3], edgecolor="#000000", linewidth=0.7,
    error_kw=dict(lw=0.75, capthick=0.75),
)

# 3. 修饰坐标轴与显著性括号
ax.set_xticks(x)
ax.set_xticklabels(["Control", "Low Dose", "High Dose"])
ax.tick_params(axis="x", which="minor", length=0)
ax.set_ylim(0, 40)
ax.set_ylabel("Relative Expression (a.u.)")
add_significance_bracket(ax, 0, 1, 27.5, "**")
add_significance_bracket(ax, 0, 2, 36.0, "***")

# 4. 导出 SVG / PDF / LZW-TIFF / PNG
save_publication_figure(fig, "output/fig1_expression", formats=("png", "svg", "pdf", "tiff"), dpi=600)
```

运行内置示例合集：

```bash
python3 examples/demo_gallery.py
python3 examples/palette_showcase.py
```

---

## 📏 期刊尺寸与排版规范

| 投稿版式 | Cell Press | Nature | PNAS / 通用 | 推荐基础字号 | 推荐线条粗细 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **单栏（1 col）** | `85 mm` | `89 mm` | `85–90 mm` | `7.5–9 pt` | `0.75–1.2 pt` |
| **1.5 栏（1.5 col）** | `114 mm` | `120–136 mm` | `114 mm` | `7.5–9 pt` | `0.75–1.2 pt` |
| **双栏整版（2 col）** | `174 mm` | `183 mm` | `172–178 mm` | `7.5–9 pt` | `0.75–1.2 pt` |
| **密集子图（<= 60 mm）** | `57 mm`（2×2） | — | `55 mm`（3 栏） | `5.5–6.5 pt` | `0.5–0.85 pt` |

> [!TIP]
> 完整规范（包含 DPI 要求：`彩图 >= 300 dpi`、`组合图 >= 500–600 dpi`、`线图 1000 dpi`，以及标准三线表规范）请查看 [references/format_and_journal_specs.md](./references/format_and_journal_specs.md)。

---

## 📚 支持图表图谱

<details>
<summary><b>点击展开查看第 4–7 章与第 9 章覆盖的科研图表类型（详细规范见 references/chart_catalog.md）</b></summary>

- **关系型图表（Ch. 4）**：散点图与轴须散点图、中轴散点图、分组散点图、火山图、九象限散点图、气泡+颜色映射图、点线图/折线图、2D 瀑布图（Y 偏移堆积线图）、填充面积图、等高线图与带标签热图
- **比较型图表（Ch. 5）**：克利夫兰点图与棒棒糖图、2D 柱状图/条形图、截断柱状图、交错分组柱状图、堆积柱状图与 100% 归一化分组堆积图
- **构成型图表（Ch. 6）**：2D 饼图与环形图、复合饼图、旭日图、雷达图、南丁格尔玫瑰图、不等宽柱状图
- **分布型与统计图表（Ch. 7 & Ch. 9）**：蜂群图与柱状散点图、箱线图与箱体+散点+正态曲线衍生图、均值±95% CI 区间图、小提琴图、边际图、脊线图、频数直方图+概率分布曲线、ROC 曲线与 Kaplan-Meier 生存曲线

</details>

---

## 🧩 API 速查

<details>
<summary><b>点击展开查看 scripts/origin_style.py 核心函数与仓库目录</b></summary>

### 仓库结构

```text
origin-scientific-plotting/
├── SKILL.md                         # Antigravity Skill 主规范入口
├── README.md                        # 项目说明文档
├── LICENSE                          # MIT 开源协议
├── references/
│   ├── format_and_journal_specs.md  # 期刊物理尺寸、字体、线宽、导出与三线表规范
│   ├── color_palettes.md            # 原书精确配色 HEX 与搭配法则
│   └── chart_catalog.md             # Ch.4–7 & Ch.9 各图表细节规则
├── scripts/
│   └── origin_style.py              # 核心 Matplotlib 样式、配色、标注与导出引擎
└── examples/
    ├── demo_gallery.py              # 2×2 双栏出版级组合图示例
    ├── palette_showcase.py          # 配色板与坐标轴主题展示卡生成脚本
    ├── origin_demo_composite.*      # 示例导出产物（PNG / SVG / PDF / LZW-TIFF）
    └── origin_palettes_showcase.png # 配色与主题可视化参考图
```

### 核心函数

- `create_origin_figure(width_mm, aspect, nrows, ncols, theme, palette, font, context, cjk)` — 按毫米级期刊尺寸创建画布并自动应用 Origin 样式与字体字号档位。
- `apply_origin_style(theme, palette, font, context, cjk)` — 全局配置 Matplotlib `rcParams`（字体嵌入、朝内刻度、框线线宽、色环）。
- `style_axes(ax, theme, ticks_top_right, minor_ticks, minor_x, minor_y, grid, central_origin)` — 精细控制单个子图的边框、主次刻度与中心轴。
- `style_legend(ax, frameon, loc, edgecolor, linewidth)` — 生成 Origin 风格纯白细黑框图例。
- `plot_origin_boxplot(ax, groups, labels, palette, show_points, show_mean, width)` — 一键绘制同色系浅填深边箱线图 + 抖动散点 + 均值方块。
- `add_significance_bracket(...)` / `add_reference_line(...)` / `add_point_callout(...)` — 添加显著性星号括号、阈值参照线及异常点指引线标注。
- `save_publication_figure(fig, out_prefix, formats, dpi)` — 导出 `PNG`、`SVG`、`PDF` 及 **LZW 无损压缩 RGB TIFF**。

</details>

---

## 📖 参考资料

- 张敏 编著. 《Origin 学术图表》. 北京：电子工业出版社，2025. ISBN `978-7-121-50503-4`.

<div align="center">
  <sub>Maintained by <a href="https://github.com/Qhf7">Qhf7</a> · Built for reproducible publication-grade scientific figures</sub>
</div>
