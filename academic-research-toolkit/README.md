# Academic Research Toolkit

> A research-oriented toolkit for Hermes Agent: reusable academic skills plus `prcli`, a lightweight Paper CLI for search, reading, citation, writing, figures, and Feishu/Lark delivery.

本目录是 `researchSkills` 仓库中的一个独立子项目，采用**新建文件夹**方式存放，避免覆盖仓库原有内容。

## What is included?

```text
academic-research-toolkit/
├── README.md                 # 本说明文档
├── academic-skills/          # Hermes Agent 学术 skills 集合
│   ├── README.md
│   ├── skills-index.json
│   └── skills/
└── prcli/                    # Paper CLI 源码
    ├── README.md
    ├── setup.py
    ├── requirements.txt
    ├── config.example.yaml
    └── prcli/
```

## Components

### 1. `academic-skills/`

A curated collection of academic/research skills for Hermes Agent. It currently contains **26 skills** grouped into five categories:

| Category | Representative skills | Use cases |
|---|---|---|
| Nature / high-impact journal workflow | `nature-writing`, `nature-polishing`, `nature-citation`, `nature-figure`, `nature-response`, `nature-reader` | Manuscript writing, polishing, citations, figures, reviewer responses, full-paper reading/translation |
| Literature search & knowledge base | `arxiv`, `llm-wiki`, `blogwatcher` | arXiv search, literature monitoring, knowledge-base construction |
| Academic writing & tool development | `research-paper-writing`, `integrated-academic-cli` | ML paper writing and academic CLI workflow design |
| Reading / OCR / notes / presentation | `ocr-and-documents`, `obsidian`, `powerpoint`, `youtube-content`, `manim-video` | PDF/OCR extraction, notes, slides, video transcript summaries, math animations |
| ML/MLOps research utilities | `mlops-suite`, `evaluating-llms-harness`, `serving-llms-vllm`, `segment-anything-model`, `audiocraft-audio-generation`, `jupyter-live-kernel` | LLM evaluation, vLLM serving, ML experiments, segmentation/audio models, Jupyter workflows |

See [`academic-skills/README.md`](./academic-skills/README.md) and [`academic-skills/skills-index.json`](./academic-skills/skills-index.json) for the full list.

### 2. `prcli/`

`prcli` is a Python command-line toolkit for academic paper workflows:

- `search`: search arXiv papers by topic, keywords, date range, or arXiv ID
- `read`: create paper readers from PDF/arXiv inputs, including bilingual and HTML outputs
- `cite`: extract/manage references and BibTeX-style outputs
- `write`: polish text and generate writing scaffolds
- `figure`: audit or assist scientific figures
- `feishu`: send messages or create Feishu/Lark documents

See [`prcli/README.md`](./prcli/README.md) for command examples.

## Installation

### Install Hermes skills

Clone this repository and copy the packaged skills into your Hermes skills directory:

```bash
git clone https://github.com/ashleyxly/researchSkills.git
cd researchSkills/academic-research-toolkit
cp -r academic-skills/skills/* ~/.hermes/skills/
```

Then restart Hermes or start a new session. In a running session, use `/reset` after installing new skills.

You can verify installed skills with:

```bash
hermes skills list
# or inside Hermes
/skill nature-reader
```

### Install `prcli`

```bash
cd researchSkills/academic-research-toolkit/prcli
python -m pip install -r requirements.txt
python -m pip install -e .
```

Optional conda environment example:

```bash
conda create -n nty-agent python=3.10 -y
conda activate nty-agent
python -m pip install -r requirements.txt
python -m pip install -e .
```

Create a local config from the example:

```bash
cp config.example.yaml config.yaml
# Edit config.yaml for your local work_dir, paper_dir, and Feishu target.
```

## Quick start

### Hermes skills

Ask Hermes to load a skill when working on academic tasks:

```text
/skill nature-reader
/skill nature-writing
/skill nature-figure
```

Example requests:

```text
请用 nature-reader 帮我把这篇 PDF 做成中英文对照阅读版。
请用 nature-writing 帮我重写 introduction 的论证结构。
请用 nature-citation 为这段话补充 Nature/CNS 相关引用。
```

### prcli

```bash
# Search MPC-related papers
prcli search --topic mpc --last-7-days

# Search by custom query
prcli search --query "secure multi-party computation" --max-results 20

# Build a bilingual reader from a PDF
prcli read /path/to/paper.pdf --bilingual --html --output ./reading

# Extract citations
prcli cite --file paper.md --output refs.bib
```

## Notes on privacy and local configuration

- `prcli/config.yaml` is intentionally not committed. Use `config.example.yaml` as a template.
- Feishu/Lark chat IDs, local absolute paths, API keys, and generated paper outputs should stay local.
- The packaged skills may include workflow references and templates. Review before publishing if you add private notes later.

## Maintenance

Recommended update workflow:

1. Update the original skill under `~/.hermes/skills/` or update `prcli` locally.
2. Copy the changed skill or code into this folder.
3. Check for generated files before committing:

```bash
find academic-research-toolkit -name '__pycache__' -o -name '*.pyc' -o -name '*.egg-info'
```

4. Commit only source files, docs, templates, and examples.

## License

Unless otherwise specified by individual upstream skills or files, this toolkit is shared under the MIT license included with the packaged skills.
