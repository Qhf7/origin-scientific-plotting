<div align="center">
  <img src="docs/assets/banner.png" alt="Origin Scientific Plotting — 基于《Origin 学术图表》的科研绘图技能" width="100%">

  <h3>把《Origin 学术图表》的配色、字号、线宽与导出规范，变成一句指令就能调用的绘图技能</h3>

  <p><sub>Origin 2025 标准 · Arial 字体 · 85 / 114 / 174 mm 期刊栏宽 · 同色系深浅配色 · SVG / PDF / LZW-TIFF 一键导出</sub></p>

  <p>
    <a href="#specs"><img src="https://img.shields.io/badge/Origin_2025-Publication_Standard-1A6FDF?style=flat-square" alt="Origin 2025 Standard"></a>
    <a href="#quickstart"><img src="https://img.shields.io/badge/Python-3.10%2B-37AD6B?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+"></a>
    <a href="scripts/origin_style.py"><img src="https://img.shields.io/badge/Matplotlib-Style_Engine-515151?style=flat-square" alt="Matplotlib"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-CC9900?style=flat-square" alt="License MIT"></a>
    <a href="#catalog"><img src="https://img.shields.io/badge/Charts-40%2B_types-B177DE?style=flat-square" alt="Chart types"></a>
    <a href="CITATION.cff"><img src="https://img.shields.io/badge/Cite-CITATION.cff-ED0000?style=flat-square" alt="Cite"></a>
  </p>

  <p>
    <img src="https://img.shields.io/github/stars/Qhf7/origin-scientific-plotting?style=flat-square&color=F14040&label=stars" alt="Stars">
    <img src="https://img.shields.io/github/forks/Qhf7/origin-scientific-plotting?style=flat-square&color=37AD6B&label=forks" alt="Forks">
    <img src="https://img.shields.io/github/last-commit/Qhf7/origin-scientific-plotting?style=flat-square&color=1A6FDF&label=last%20commit" alt="Last commit">
    <img src="https://img.shields.io/github/repo-size/Qhf7/origin-scientific-plotting?style=flat-square&color=8C8C8C&label=size" alt="Repo size">
  </p>

  <p>
    <a href="#overview">概述</a> ·
    <a href="#preview">效果预览</a> ·
    <a href="#palettes">配色体系</a> ·
    <a href="#specs">排版规范</a> ·
    <a href="#catalog">图表图谱</a> ·
    <a href="#quickstart">快速开始</a> ·
    <a href="#api">API 速查</a> ·
    <a href="#faq">FAQ</a>
  </p>
</div>

<a id="overview" name="overview"></a>

## 📌 概述

科研配图真正难的不是“把图画出来”，而是让它在 **85 mm** 的栏宽里以小字号依然清晰可读，配色经得起审稿人和印刷厂的审视，导出的文件能直接通过投稿系统。

本项目把《Origin 学术图表》（张敏 编著，电子工业出版社，2025）9 章中分散的制图规范，固化成了两个可直接使用的产物：

- **一个 Agent Skill**（[`SKILL.md`](SKILL.md)）—— 让 AI 助手在作图时自动遵守尺寸、字体、线宽、配色与导出规则；
- **一个 Python 样式引擎**（[`scripts/origin_style.py`](scripts/origin_style.py)）—— 把同一套规范封装成 `create_origin_figure()`、`style_axes()`、`save_publication_figure()` 等可复用函数。

| 常见痛点 | 本项目的解法 |
| :--- | :--- |
| 出图后拖进 Word 一缩放，字号和线宽全乱 | 直接按 **85 / 114 / 174 mm** 物理尺寸出图，固定缩放因子 = 1，所见即所得 |
| 默认 matplotlib 配色“一眼就是代码画的” | 内置原书 **5 套离散色板**（逐色 HEX 提取）+ **4 套连续映射** |
| 四边边框、朝内刻度、图例样式要一个个手调 | `theme="origin-box"` 一行统一，另附 4 套坐标轴风格 |
| 显著性括号、阈值参照线、异常点指引线要自己算坐标 | `add_significance_bracket()` / `add_reference_line()` / `add_point_callout()` |
| TIFF 动辄几十 MB，投稿系统传不上去 | **RGB + LZW 无损压缩**，体积通常降到 1/10 |

---

<a id="preview" name="preview"></a>

## 🖼️ 效果预览

<p align="center">
  <img src="examples/origin_demo_composite.png" alt="174 mm 双栏 2×2 科研组合图示例" width="92%">
</p>

<p align="center"><sub><b>▲ 174 mm（Cell 双栏）2×2 组合图</b>　A. 分组散点（Bold1 同色系 + 50% 透明叠加 + 异常点指引线）　B. 火山图（阈值参照线 + 基因标注）　C. Lancet 配色分组柱状图（星号显著性括号）　D. Origin 箱线散点组合图（浅色填充 + 深色描边 + 均值方块）</sub></p>

<details>
<summary><b>同一组数据，默认样式与本技能样式的差别</b>（点击展开）</summary>

<p align="center">
  <img src="docs/assets/style-comparison.png" alt="matplotlib 默认样式与 origin_style 样式对比" width="96%">
</p>

<p align="center"><sub>左：matplotlib 默认输出（DejaVu Sans、默认色环、外向刻度、无边距）　右：<code>origin_style</code>（Arial、Origin 框线、朝内主次刻度、Lancet 配色、显著性括号）</sub></p>

</details>

---

## ✨ 核心能力

| 维度 | 实现内容 | 原书章节 |
| :--- | :--- | :--- |
| 📐 **物理尺寸** | Cell `85 / 114 / 174 mm`、Nature `89 / 183 mm`、PNAS `178 mm`、A4 Word `146.4 mm`、2×2 子图 `57 mm`，按毫米直接创建画布 | `1.2` · `1.4.2` · `8.5.2` |
| 🎨 **原书配色** | `Color4Line`、`Bold1`、`Lancet`、`Paired`、`Candy` 五套离散色板与浅色衍生色；`viridis(_r)`、`custom_polar`、`watermelon` 连续映射 | `4.1` · `5.2` · `6.15` · `8.3.1` |
| 🖋 **排版与线宽** | 默认 `Arial / Helvetica`（可切 `Times New Roman` 与中文字体回退）；标准档 `7.5–9 pt`、紧凑子图 `5.5–6.5 pt`；线宽 `0.35–1.5 pt` | `1.2` · `1.3` · `8.5.2` |
| 📏 **坐标轴与标注** | `origin-box` / `origin-open` / `origin-central` / `ggplot2-gray` / `seaborn-grid` 五套主题；显著性括号、参照线分区、指引线标注 | `3.5.2` · `4.1.1–4.1.5` · `8.3.3` |
| 📦 **出版级导出** | 矢量 `SVG` + 嵌入字体 `PDF`（`fonttype=42`），光栅 `TIFF`（RGB + LZW，300 / 600 / 1000 dpi）与 `PNG` 预览 | `1.4.3–1.4.7` · `8.5.2` |

---

<a id="palettes" name="palettes"></a>

## 🎨 配色体系

<p align="center">
  <img src="docs/assets/palette-board.png" alt="Origin 学术图表配色板与连续映射" width="100%">
</p>

| 色板 | 色数 | 典型场景 | 原书 |
| :--- | :---: | :--- | :--- |
| `color4line` | 12 + 12 | Origin 2025 默认；单/多序列线图、柱状图、箱体、直方图 | `4.1.1` · `7.1.1` · `8.2.1` |
| `bold1` | 9 + 9 | 分组散点、火山图、高对比度分类 | `4.1.3` · `4.1.4` |
| `lancet` | 9 + 9 | `ggsci` Lancet 期刊配色，医学与临床图首选 | `8.3.1` |
| `paired` | 6 + 6 | 深浅配对：分组/堆积柱状图、饼图（色相编码类别，明度编码子组） | `5.2.3` · `6.1` |
| `candy` | 7 | 高饱和分类对比 | `4.1.16` · `6.15` |

三条贯穿全书的配色法则：

- **同色系搭配**（`4.1.1`）：饱和基色用于描边、箱体边框与柱状描边，同色系浅色（`DERIVED_TINTS`）用于填充，散点与直方图再叠加 `alpha = 0.50`，重叠处自然加深以表达密度。
- **语义化配色**（`4.1.4`）：火山图固定 `Up = #CD3337`、`Down = #326E3B`、`No diff = #999694`；`P.adjust` 连续映射使用反向 `viridis_r`，数值越小颜色越深。
- **灰阶对比**（`1.2`）：灰色填充彼此相差需 ≥ 20%，且落在 10%–80% 灰区，避免近白或近黑。

```python
from origin_style import PALETTES, DERIVED_TINTS, VOLCANO_COLORS

PALETTES["lancet"][:3]        # ['#00468B', '#ED0000', '#42B540']  基色：描边 / 边框
DERIVED_TINTS["lancet"][0]    # '#80A3C5'                          浅色：填充
VOLCANO_COLORS["Up"]          # '#CD3337'                          语义色：上调
```

---

<a id="specs" name="specs"></a>

## 📏 期刊尺寸与排版规范

| 版式 | Cell Press | Nature | PNAS / 通用 | 推荐字号 | 推荐线宽 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **单栏** | `85 mm` | `89 mm` | `85–90 mm` | `7.5–9 pt` | `0.75–1.2 pt` |
| **1.5 栏** | `114 mm` | `120–136 mm` | `114 mm` | `7.5–9 pt` | `0.75–1.2 pt` |
| **双栏整版** | `174 mm` | `183 mm` | `172–178 mm` | `7.5–9 pt` | `0.75–1.2 pt` |
| **密集子图（≤ 60 mm）** | `57 mm`（2×2） | — | `55 mm`（3 栏） | `5.5–6.5 pt` | `0.5–0.85 pt` |

四项硬性约定：

1. **缩放因子恒为 1**：按目标栏宽直接出图，不依赖在 Word / PPT 里二次缩放，否则字号必然失真。
2. **字体**：`Arial` / `Helvetica` 为默认无衬线字体，可按期刊要求切 `Times New Roman`；PDF 嵌入字体（`fonttype = 42`），SVG 保留可编辑文本。
3. **字号档位**：刻度 `7.5 pt`、轴标题 `8.5 pt`、图例 `7.5 pt`、面板字母 `10.5 pt` 加粗；子图宽度 ≤ 60 mm 时自动降到 `5.5–6.5 pt`。
4. **线宽**：主数据线 `1.0 pt`，框线与主刻度 `0.75 pt`，误差棒、次刻度与参照线 `0.6–0.85 pt`，不低于 Cell 要求的 `0.35 pt`。

> [!TIP]
> 完整规范——包括 DPI 要求（彩图 ≥ 300 dpi、组合图 500–600 dpi、纯线图 1000 dpi）、导出压缩策略与三线表规范——见 [`references/format_and_journal_specs.md`](references/format_and_journal_specs.md)。

---

## 🔄 绘图工作流

```mermaid
flowchart LR
    A["① 定尺寸<br/>85 / 114 / 174 mm"] --> B["② 选图表<br/>关系 / 比较 / 构成 / 分布"]
    B --> C["③ 套主题与配色<br/>origin-box + 原书色板"]
    C --> D["④ 加统计标注<br/>显著性括号 / 参照线 / 指引线"]
    D --> E["⑤ 出版级导出<br/>SVG · PDF · LZW-TIFF"]
    E --> F["⑥ 视觉核验<br/>无裁切、无重叠、色值一致"]
```

---

<a id="quickstart" name="quickstart"></a>

## 🚀 快速开始

### 方式一：作为 Agent Skill 安装

把仓库克隆到 Agent 的 skills 目录即可被自动检索到（项目级 `.agents/skills/` 或全局 `~/.gemini/config/skills/`）：

```bash
# 项目级安装
mkdir -p .agents/skills
git clone https://github.com/Qhf7/origin-scientific-plotting.git .agents/skills/origin-scientific-plotting

# 或全局安装（所有项目可用）
mkdir -p ~/.gemini/config/skills
git clone https://github.com/Qhf7/origin-scientific-plotting.git ~/.gemini/config/skills/origin-scientific-plotting
```

安装后直接用自然语言描述需求即可：

> “用 `origin-scientific-plotting`，按 Cell 单栏（85 mm）和 Lancet 配色画这组实验数据的柱状图，加显著性括号，导出 SVG 和 600 dpi TIFF。”

### 方式二：作为 Python 绘图库使用

依赖：`python >= 3.10`、`matplotlib`、`numpy`、`pillow`。

```python
import sys
import numpy as np

sys.path.insert(0, "scripts")
from origin_style import (
    PALETTES,
    add_significance_bracket,
    create_origin_figure,
    save_publication_figure,
    style_legend,
)

# 1. 按 Cell 单栏宽度（85 mm）创建画布，自动套用 Origin 框线与字号档位
fig, ax = create_origin_figure(width_mm="cell_1col", aspect=0.78,
                               theme="origin-box", palette="lancet")

# 2. 绘图：同色系描边 + 误差棒
x = np.arange(3)
means, stds = [14.2, 22.8, 31.5], [1.4, 2.1, 2.6]
ax.bar(x, means, yerr=stds, width=0.52, capsize=3,
       color=PALETTES["lancet"][:3], edgecolor="#000000", linewidth=0.7,
       error_kw=dict(lw=0.75, capthick=0.75))

# 3. 坐标轴与统计标注
ax.set_xticks(x)
ax.set_xticklabels(["Control", "Low Dose", "High Dose"])
ax.tick_params(axis="x", which="minor", length=0)
ax.set_ylim(0, 40)
ax.set_ylabel("Relative Expression (a.u.)")
add_significance_bracket(ax, 0, 1, 27.5, "**")
add_significance_bracket(ax, 0, 2, 36.0, "***")

# 4. 一键导出：SVG / PDF（嵌入字体）/ LZW-TIFF / PNG
save_publication_figure(fig, "output/fig1_expression",
                        formats=("png", "svg", "pdf", "tiff"), dpi=600)
```

### 方式三：运行内置示例

```bash
git clone https://github.com/Qhf7/origin-scientific-plotting.git
cd origin-scientific-plotting
pip install matplotlib numpy pillow

python examples/demo_gallery.py      # 2×2 双栏组合图
python examples/palette_showcase.py  # 配色板与坐标轴主题展示卡
```

| 输出文件 | 格式要点 | 用途 |
| :--- | :--- | :--- |
| `origin_demo_composite.svg` | 矢量、文本可编辑 | 进 Illustrator 微调 |
| `origin_demo_composite.pdf` | 矢量、Arial 嵌入（`fonttype=42`） | 直接投稿 / LaTeX |
| `origin_demo_composite.tiff` | RGB、LZW 无损压缩、300 dpi | 期刊生产系统 |
| `origin_demo_composite.png` | 300 dpi 预览 | README、组会汇报 |

---

<a id="catalog" name="catalog"></a>

## 📚 图表图谱

<details>
<summary><b>Ch.4–7 与 Ch.9 覆盖的图表类型与关键格式</b>（点击展开）</summary>

| 章节 | 图表类型 | 关键格式要点 |
| :--- | :--- | :--- |
| **Ch.4 关系型** | 散点 / 轴须散点、中轴散点、分组散点、火山图、九象限图、气泡图、点线图、2D 瀑布图、填充面积图、等高线、标签热图 | 散点 `alpha=0.50` + 同色系描边；火山图 `x=±1`、`y=−log₁₀0.05` 虚线阈值，长宽比约 `2:3`；气泡图按重要性排序，颜色映射 `P.adjust`、面积映射 `Count` |
| **Ch.5 比较型** | 克利夫兰点图、棒棒糖图、2D 柱状/条形、截断柱、交错分组柱、堆积柱、100% 归一化堆积 | 柱状 `width≈0.6–0.75` 且描边 `0.7–0.8 pt`；Y 轴从 0 起，需截断时明确画出 `//` 断口；子组间距约 15% |
| **Ch.6 构成型** | 饼图 / 环形图、复合饼图、旭日图、雷达图、南丁格尔玫瑰图、不等宽柱 | 起始角 12 点或 3 点顺时针，扇区白色描边 `1.0 pt`；直接标注时用指引线代替图例 |
| **Ch.7 分布型** | 蜂群图、箱线图、箱体+散点+正态曲线、均值±95% CI、小提琴图、边际图、脊线图、直方图+分布曲线 | 箱体浅色填充 + 深色描边，`1.5×IQR` 须带端帽；直方图 `alpha≈0.5` 叠加 KDE 曲线；脊线图用 `viridis_r` 映射 |
| **Ch.9 统计图** | ROC 曲线、Kaplan–Meier 生存曲线 | ROC 加 `y=x` 灰色虚线基准，右下角标注 `AUC` 与 95% CI；KM 曲线带删失 `+` 记号、95% CI 阴影带与 log-rank `P` 值 |

</details>

> 逐图细则（坐标轴、图例、标注与配色映射）见 [`references/chart_catalog.md`](references/chart_catalog.md)。

---

<a id="api" name="api"></a>

## 🧩 API 速查

<details open>
<summary><b>核心函数</b></summary>

| 函数 | 作用 |
| :--- | :--- |
| `create_origin_figure(width_mm, aspect, nrows, ncols, theme, palette, font, context, cjk)` | 按毫米级期刊尺寸创建画布，自动应用 Origin 样式与字号档位 |
| `apply_origin_style(theme, palette, font, context, cjk)` | 全局配置 `rcParams`：字体回退栈、朝内刻度、框线线宽、色环 |
| `style_axes(ax, theme, ticks_top_right, minor_ticks, minor_x, minor_y, grid, central_origin)` | 精细控制单个子图的边框、主次刻度与中轴 |
| `style_legend(ax, frameon, loc, edgecolor, linewidth)` | Origin 风格直角黑框图例（纯白底、`0.6 pt` 描边、无阴影） |
| `plot_origin_boxplot(ax, groups, labels, palette, show_points, show_mean, width)` | 一键绘制同色系浅填深边箱线图 + 抖动散点 + 均值方块 |
| `add_significance_bracket(ax, x1, x2, y, text, ...)` | 星号显著性括号（`*` / `**` / `***` / `ns`），自动预留 Y 轴头部空间 |
| `add_reference_line(ax, value, axis, label, ...)` | 阈值参照线，支持半透明阴影分区 |
| `add_point_callout(ax, x, y, text, ...)` | 异常点 / 关键点指引线标注 |
| `save_publication_figure(fig, out_prefix, formats, dpi)` | 导出 PNG / SVG / PDF / LZW 无损压缩 RGB TIFF |

</details>

<details>
<summary><b>仓库结构</b></summary>

```text
origin-scientific-plotting/
├── SKILL.md                          # Agent Skill 主入口：五步绘图工作流与硬性规范
├── README.md
├── CITATION.cff                      # 引用信息（GitHub 直接显示 Cite 按钮）
├── LICENSE                           # MIT
├── references/
│   ├── format_and_journal_specs.md   # 尺寸、字体、线宽、坐标轴、导出、三线表
│   ├── color_palettes.md             # 逐色 HEX、同色系衍生色、连续映射规则
│   └── chart_catalog.md              # Ch.4–7 & Ch.9 各图表的细节规则
├── scripts/
│   └── origin_style.py               # 样式、配色、标注与导出的核心引擎
├── examples/
│   ├── demo_gallery.py               # 2×2 双栏出版级组合图
│   ├── palette_showcase.py           # 配色板与主题展示卡
│   └── origin_demo_composite.*       # 示例产物（PNG / SVG / PDF / LZW-TIFF）
└── docs/
    └── assets/
        ├── banner.png                # README 头图
        ├── palette-board.png         # 配色板（基色 + 浅色衍生色）
        ├── style-comparison.png      # 默认样式 vs origin_style 对比
        └── make_assets.py            # 上述三张图的生成脚本
```

</details>

---

<a id="faq" name="faq"></a>

## ❓ FAQ

<details>
<summary><b>没有安装 Arial，字体会不会变成方框？</b></summary>

不会。引擎内置字体回退栈（`Arial → Helvetica → Helvetica Neue → DejaVu Sans`，中文回退到 `PingFang SC / Hiragino Sans GB / Noto Sans SC`），并可通过 `create_origin_figure(font="Times New Roman", cjk=True)` 切换衬线体与中文字体。
</details>

<details>
<summary><b>为什么导出的 TIFF 比 PNG 还小？</b></summary>

TIFF 使用 LZW 无损压缩并按 RGB 存储，比起未压缩的逐像素数据通常能小一个数量级；它保留了印刷所需的 300–600 dpi 与无损色值，是投稿系统的标准格式。
</details>

<details>
<summary><b>可以直接用 seaborn / pandas 绘图吗？</b></summary>

可以。先调用 `apply_origin_style()` 设定全局样式，再正常使用 seaborn 或 pandas 的绘图接口；坐标轴细节用 `style_axes(ax)` 补齐即可。
</details>

<details>
<summary><b>配色数值是从哪里来的？</b></summary>

全部色值逐色取自原书图表（第 4、5、6、8 章）并写入 [`references/color_palettes.md`](references/color_palettes.md)，包括基色、50% 浅色衍生色与反转 `viridis_r` 的映射方向。
</details>

---

## 📖 引用

如果本项目的规范或代码对你的论文、课程或工具链有帮助，欢迎引用原书与仓库：

```bibtex
@book{zhang2025origin,
  title     = {Origin 学术图表},
  author    = {张敏},
  publisher = {电子工业出版社},
  address   = {北京},
  year      = {2025},
  isbn      = {978-7-121-50503-4}
}
```

---

## 📄 License

代码与文档以 [MIT License](LICENSE) 发布；书中的图形规范与配色数值版权归原作者及出版方所有，本项目仅作学习与科研绘图用途的规范化整理。

<div align="center">
  <br>
  <sub>Built for reproducible, publication-grade scientific figures · Maintained by <a href="https://github.com/Qhf7">Qhf7</a></sub>
  <br><br>
  <a href="#top">回到顶部 ↑</a>
</div>
