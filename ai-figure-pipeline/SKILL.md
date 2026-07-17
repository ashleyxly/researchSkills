---
name: ai-figure-pipeline-v2
description: "Generate publication-quality figures for papers and textbooks using TikZ/LaTeX, DeTikZify-style image-to-TikZ reconstruction, and AI raster illustration. Use when the user asks to draw, recreate, or refine a scientific diagram, architecture figure, sample path, flowchart, chart, or conceptual illustration, including screenshot-to-TikZ conversion and compile-ready LaTeX output."
---

# AI Figure Pipeline

> 统一的 AI 辅助画图 skill。默认优先精确矢量，其次语义重建，最后才是概念性插图。

## 1. 文件结构

| 文件 | 作用 |
|---|---|
| `SKILL.md` | 主流程、路线判断、输出规则 |
| `agents/openai.yaml` | skill 列表与默认提示词元数据 |
| `references/tikz.md` | TikZ 分支规则，来自论文级绘图规范 |
| `references/detikzify.md` | 图片 / 草图转 TikZ 的语义重建流程 |
| `references/raster.md` | AI 插图分支的 prompt 与预览流程 |
| `assets/` | 原始参考图片与示例素材 |

## 2. 路线判断

先判断任务属于哪一类，再进入对应分支。

| 场景 | 默认路线 | 输出 |
|---|---|---|
| 精确数学图、流程图、结构图、样本路径、论文插图 | TikZ | `.tex` |
| 科学图表、手绘草图、论文图片，要求保留语义结构 | DeTikZify 风格的 TikZ 重建 | `.tex` |
| 概念图、装饰图、封面图、真实感插图 | AI raster illustration | 图片 + prompt |
| 用户明确要求网页图表编辑器 | 继续走图表分支 | `option` / `Highcharts.chart(...)` |

默认顺序：

1. TikZ
2. DeTikZify
3. AI raster

如果用户没有明确说明，但图形需要严格几何精度，就不要走 raster。

## 3. 统一工作流

### 3.1 先收集信息

先确认这些信息：

- 图的类型
- 输入来源：文字、表格、截图、论文图、草图
- 输出目标：prompt、LaTeX/TikZ、JavaScript 配置、或图片
- 精度要求：精确、近似、概念
- 标签、单位、章节号、文件名
- 是否需要复用 `assets/` 里的参考图

### 3.2 再选分支

- 需要精确可编译输出时，走 `TikZ`
- 需要从图片/草图恢复语义结构时，走 `DeTikZify`
- 需要非精确、偏审美的图像时，走 `AI raster`

### 3.3 最后验证

- TikZ 先编译，再看 PDF
- DeTikZify 先重建，再和原图比对
- AI raster 先预览，再决定是否保存

## 4. TikZ 分支

### 4.1 何时使用

以下场景优先使用 TikZ：

- 标准论文配图
- 系统结构图、协议信息流、分层架构图
- 几何图、函数图、坐标图
- 马尔可夫链、随机过程样本路径
- 任何需要精确控制位置、尺度、箭头、标签的图

### 4.2 代码骨架

使用论文级 TikZ 头部模板：

```latex
\documentclass[tikz, class=ctexart, border=2mm]{standalone}
\input{../tikzsettings.tex}
\usepackage{amsmath}

\begin{document}
\begin{tikzpicture}[chihao_base]
  % figure code
\end{tikzpicture}
\end{document}
```

### 4.3 颜色与样式

| 颜色 | 角色 | 用途 |
|---|---|---|
| `VetusMuscus` | 结构色 | 坐标轴、边框、标签、边 |
| `PropColor` | 主色 | 路径、主流程、强调边 |
| `DefColor` | 次色 | 辅助线、期望线、填充 |
| `ExColor` | 辅助强调 | 注释、次级分支 |
| `ThmColor` | 深色 | 少量强调 |

禁止直接使用默认 LaTeX 标准色名作为主色，例如 `red`、`blue`、`green`、`orange`、`purple`。

### 4.4 推荐模式

| 模式 | 触发条件 | 处理方式 |
|---|---|---|
| A. Skeleton reuse | 已有高度相似模板 | 复制骨架，替换内容，不动布局 |
| B. Remix | 需要组合两个现成图式 | 按模块重组，保留主布局逻辑 |
| C. From scratch | 没有合适模板 | 从零设计，但先写布局注释再编码 |
| D. Import existing `.tex` | 用户已有 TikZ 文件 | 作为新 skeleton，直接演化 |

复杂图优先用 A 或 B。只有没有合适骨架时才走 C。

### 4.5 复杂图原则

- 先保结构，再修风格
- 先排版，再填细节
- 先跑通最小可编译版本，再扩展模块
- 大图不要一次性写到底，优先模块化推进
- 图里若有随机元素，必须固定 seed

### 4.6 验证

编译与检查顺序：

1. `xelatex` 编译
2. `pdftoppm` 转 PNG
3. 看 PDF/PNG 中的标签、轴、箭头、间距
4. 需要时再运行图像差异检查

推荐输出仍然是完整 `.tex` 文件，不要只给片段。

### 4.7 插入书稿

如果是书稿图，优先使用已有插图宏：

```latex
\incmn{figures/ch{NN}-{name}.tex}[标题][fig:label]
\incfig{figures/ch{NN}-{name}.tex}[标题][fig:label]
```

## 5. DeTikZify 分支

### 5.1 何时使用

当用户给出以下内容时，优先走这个分支：

- 科学论文里的图
- 手绘草图
- 截图里的科学图表
- 需要保留语义关系而不是只追求外观的任务

### 5.2 要保留的内容

重建时必须保留：

- 拓扑关系
- 箭头方向
- 坐标轴与刻度
- 标签和注释
- 相对几何位置
- 组块顺序和层次

### 5.3 工作流

1. 识别图形类型
2. 提取原图的基本图元
3. 映射成 TikZ 结构
4. 编译渲染
5. 对照原图修正

如果标签不清楚，先问上下文，不要盲猜。

## 6. AI Raster 分支

### 6.1 何时使用

只在图不要求精确几何时使用：

- 概念插图
- 封面图
- 物理过程的视觉化
- 不适合 TikZ 的真实感图像

### 6.2 Prompt 结构

把 prompt 分成三层：

1. 风格前缀
2. 内容描述
3. 技术后缀

要求模型输出干净、可印刷、无水印、无边框的图片。

### 6.3 流程

1. 生成 prompt
2. 预览
3. 让用户确认
4. 再保存

不要把 raster 分支用于精确的数学图。

## 7. 输出规则

- 用户要 TikZ，就输出完整可编译的 `.tex`
- 用户要图像转 TikZ，就先做语义重建，再输出 TikZ
- 用户要概念图，就输出 prompt 并完成预览流程
- 用户没说清楚时，优先选精确度更高的路线

## 8. 质量检查

- 路线是否选对
- TikZ 是否可编译
- 颜色是否符合论文风格
- 标签是否清楚且未遮挡
- 图像分支是否已预览后再保存
- 是否保留了图的语义结构，而不是只复制外观

