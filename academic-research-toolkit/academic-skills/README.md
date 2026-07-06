# Academic Skills for Hermes Agent

> Curated academic/research skills packaged as part of `academic-research-toolkit`.

这个仓库整理了本机 Hermes Agent 中偏学术/科研用途的 Skills，覆盖文献检索、论文阅读翻译、Nature/CNS 风格写作、引用、图表、审稿回复、PPT、OCR、知识库、ML/MLOps 科研辅助等工作流。

## 安装方式

### 方式 A：克隆后复制到本地 Hermes skills

```bash
git clone https://github.com/ashleyxly/researchSkills.git
cd researchSkills/academic-research-toolkit
cp -r academic-skills/skills/* ~/.hermes/skills/
# 然后在 Hermes 中 /reset 或重启会话
```

### 方式 B：单个 skill 安装

如果仓库公开，可以用 Hermes 直接安装某个 `SKILL.md` URL：

```bash
hermes skills install https://raw.githubusercontent.com/ashleyxly/researchSkills/main/academic-research-toolkit/academic-skills/skills/<category>/<skill>/SKILL.md
```

## Skills 清单

### Nature/高水平期刊论文全流程

| Skill | 路径 | 说明 |
|---|---|---|
| `nature-academic-suite` | `skills/research/nature-academic-suite/SKILL.md` | Complete suite for Nature-style academic work: search, citation, writing, figures, responses, and more. |
| `nature-academic-search` | `skills/nature-academic-search/SKILL.md` | Multi-source literature search, citation verification, MeSH search strategy, citation file management (.nbib/.ris/.bib conversion), and reference management ... |
| `nature-citation` | `skills/nature-citation/SKILL.md` | Add strict Nature/CNS citations to manuscript text by splitting long passages into citable segments, searching only accepted flagship and subjournal titles f... |
| `nature-data` | `skills/nature-data/SKILL.md` | Prepare, audit, or revise Nature-ready Data Availability statements, data repository plans, dataset citations, and FAIR metadata checklists for manuscripts. ... |
| `nature-figure` | `skills/nature-figure/SKILL.md` | Submission-grade Nature/high-impact journal figure workflow for Python or R. Use whenever the user asks to create, revise, audit, or polish manuscript figure... |
| `nature-paper2ppt` | `skills/nature-paper2ppt/SKILL.md` | Build a complete but efficient Nature-style Chinese PPTX presentation from a scientific paper, preprint, PDF, article text, abstract, figure legends, or read... |
| `nature-polishing` | `skills/nature-polishing/SKILL.md` | Polish, restructure, or translate academic prose into Nature-leaning English using writing-strategy principles, curated Nature/Nature Communications article ... |
| `nature-reader` | `skills/nature-reader/SKILL.md` | Build full-paper Chinese-English side-by-side, figure/table-aware, source-grounded Markdown readers for journal or conference papers from PDF, DOI, arXiv, pu... |
| `nature-response` | `skills/nature-response/SKILL.md` | Draft, audit, or revise point-by-point reviewer response letters for Nature-family manuscript revisions. Use when the user provides reviewer comments, editor... |
| `nature-writing` | `skills/nature-writing/SKILL.md` | Draft, restructure, or plan Nature-style manuscript sections from author-provided claims, results, figures, notes, or Chinese drafts. Use when the user wants... |

### 文献检索与知识库

| Skill | 路径 | 说明 |
|---|---|---|
| `arxiv` | `skills/research/arxiv/SKILL.md` | Search arXiv papers by keyword, author, category, or ID. |
| `llm-wiki` | `skills/research/llm-wiki/SKILL.md` | Karpathy's LLM Wiki: build/query interlinked markdown KB. |
| `blogwatcher` | `skills/research/blogwatcher/SKILL.md` | Monitor blogs and RSS/Atom feeds via blogwatcher-cli tool. |

### 论文写作与学术工具开发

| Skill | 路径 | 说明 |
|---|---|---|
| `research-paper-writing` | `skills/research/research-paper-writing/SKILL.md` | Write ML papers for NeurIPS/ICML/ICLR: design→submit. |
| `integrated-academic-cli` | `skills/software-development/integrated-academic-cli/SKILL.md` | Build integrated CLI tools for academic paper workflows (search, read, write, cite, figures) with nature-skills patterns and Feishu/Lark integration |

### 论文阅读/OCR/笔记/展示

| Skill | 路径 | 说明 |
|---|---|---|
| `ocr-and-documents` | `skills/productivity/ocr-and-documents/SKILL.md` | Extract text from PDFs/scans (pymupdf, marker-pdf). |
| `obsidian` | `skills/note-taking/obsidian/SKILL.md` | Read, search, create, and edit notes in the Obsidian vault. |
| `powerpoint` | `skills/productivity/powerpoint/SKILL.md` | Create, read, edit .pptx decks, slides, notes, templates. |
| `youtube-content` | `skills/media/youtube-content/SKILL.md` | YouTube transcripts to summaries, threads, blogs. |
| `manim-video` | `skills/creative/manim-video/SKILL.md` | Manim CE animations: 3Blue1Brown math/algo videos. |

### ML/MLOps科研辅助

| Skill | 路径 | 说明 |
|---|---|---|
| `mlops-suite` | `skills/mlops/mlops-suite/SKILL.md` | Complete suite for MLOps: training, inference, evaluation, deployment, and more. |
| `evaluating-llms-harness` | `skills/mlops/evaluation/lm-evaluation-harness/SKILL.md` | lm-eval-harness: benchmark LLMs (MMLU, GSM8K, etc.). |
| `serving-llms-vllm` | `skills/mlops/inference/vllm/SKILL.md` | vLLM: high-throughput LLM serving, OpenAI API, quantization. |
| `segment-anything-model` | `skills/mlops/models/segment-anything/SKILL.md` | SAM: zero-shot image segmentation via points, boxes, masks. |
| `audiocraft-audio-generation` | `skills/mlops/models/audiocraft/SKILL.md` | AudioCraft: MusicGen text-to-music, AudioGen text-to-sound. |
| `jupyter-live-kernel` | `skills/data-science/jupyter-live-kernel/SKILL.md` | Iterative Python via live Jupyter kernel (hamelnb). |

## 可选但未默认打包

- `research/polymarket`：预测市场数据查询，偏研究/市场信息，不是严格学术论文工作流。
- `creative/songwriting-and-ai-music`：包含 writing 关键词但属于音乐创作，未纳入。

## 维护建议

- 每个 skill 保持独立目录，入口文件为 `SKILL.md`。
- 大型参考材料放在对应 skill 的 `references/`、模板放在 `templates/`、脚本放在 `scripts/`。
- 更新后可用 `hermes skills list` 或 `/skill <name>` 检查是否可加载。
