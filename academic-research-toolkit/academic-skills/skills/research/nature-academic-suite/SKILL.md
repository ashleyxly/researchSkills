---
name: nature-academic-suite
description: "Complete suite for Nature-style academic work: search, citation, writing, figures, responses, and more."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [nature, academic, writing, research, citation, figures, responses]
    related_skills: [arxiv, research-paper-writing]
---

# Nature Academic Suite

Complete suite for Nature-style academic work: multi-source search, citation management, figure preparation, paper writing, and reviewer responses.

## Skills Overview

| Skill | Purpose |
|-------|---------|
| nature-academic-search | Multi-source literature search, citation verification, MeSH strategies, citation format conversion |
| nature-citation | Add strict Nature/CNS citations by splitting text into citable segments |
| nature-data | Prepare/audit/revise Nature-ready Data Availability statements and data repository plans |
| nature-figure | Submission-grade Nature/high-impact journal figure workflow for Python/R |
| nature-paper2ppt | Build Nature-style Chinese PPTX from a research paper |
| nature-polishing | Polish/restructure/translate academic prose into Nature-leaning English |
| nature-reader | Build full-paper Chinese-English side-by-side readers with figure/table awareness |
| nature-response | Draft/audit/revise point-by-point reviewer responses for Nature-family submissions |
| nature-writing | Draft/restructure/plan Nature-style manuscript sections |

## Multi-Source Literature Search (nature-academic-search)

### MCP Tools

| Tool | Source | Best For |
|------|--------|----------|
| pubmed_search_articles | PubMed MCP | Biomedical, MeSH, clinical trials |
| search_crossref | paper-search MCP | Cross-disciplinary, citation counts |
| search_arxiv | paper-search MCP | Preprints (physics, math, CS, biology) |

### Source Routing

| User need | Primary (T1) | Secondary (T2) | Last Resort (T3) |
|-----------|-------------|-----------------|-------------------|
| Medical / clinical | PubMed | Semantic Scholar | Google Scholar |
| Cross-disciplinary | CrossRef | Semantic Scholar | Scopus |
| Preprints / CS / physics | arXiv | bioRxiv / medRxiv | — |
| Exhaustive review | PubMed + CrossRef + arXiv | Semantic Scholar + bioRxiv/medRxiv | WoS / Scopus |
| Citation count sensitive | Semantic Scholar | CrossRef | — |
| Chinese literature | — | — | CNKI / 万方 (manual) |

### Workflows

| # | Workflow |
|---|----------|
| 1 | Multi-Source Literature Search |
| 2 | Citation Verification |
| 3 | MeSH Search Strategy |
| 4 | Citation File Management |
| 5 | Reference Management |

## Adding Nature Citations (nature-citation)

### When to Use

- User asks to input text and automatically get references
- Add citations to a paragraph/manuscript
- Find Nature-series or CNS support for statements
- Create text-to-reference correspondence
- "分段引用", "自动给出引用", "Nature系列引用", "CNS及子刊", "支撑文献", "补引用", "找引用"
- Export EndNote/RIS/ENW/Zotero RDF

### Process

1. Split long passages into citable segments
2. Search only accepted flagship and subjournal titles from Nature Portfolio, AAAS Science family, and Cell Press
3. Filter by publication time range
4. Export one reference-manager-ready output by default

## Data Availability Statements (nature-data)

### When to Use

- User asks about Nature data availability
- Research data sharing
- Repository selection
- Accession numbers
- Restricted/sensitive data
- Source data, supplementary datasets
- DataCite-style dataset references
- FAIR metadata for academic publication
- Chinese-to-English data availability wording for Chinese-speaking authors preparing Nature-family submissions

## Figure Preparation (nature-figure)

### When to Use

- User asks to create, revise, audit, or polish manuscript figures
- Multi-panel scientific plots
- figures4papers-style matplotlib plots
- Journal-ready SVG/PDF/TIFF outputs, especially for Nature-family or other high-impact journals

### Before Plotting

1. Define the figure's conclusion
2. Define evidence logic
3. Define export needs
4. Define review risks
5. Ask "Python or R?" if not chosen

### Supports

- matplotlib/seaborn (Python)
- ggplot2/patchwork/ComplexHeatmap (R)

### Not For

- Dashboards
- Illustrator/Figma-first infographics

## Paper to PPT (nature-paper2ppt)

### When to Use

- User asks to make slides/PPT/PPTX for journal club, group meeting, paper sharing, thesis seminar, lab meeting, department report, or academic presentation from a research paper (not just medical papers)

### Process

1. Identify paper type and argument
2. Select only figures needed for the story
3. Write Chinese slide content and speaker notes
4. Create actual .pptx deck
5. Perform lightweight verification with cross-platform Python tooling by default

## Polishing Prose (nature-polishing)

### When to Use

- User asks to polish a manuscript paragraph, abstract, introduction, results, discussion, conclusion, title, methods section, or Chinese academic draft for publication-quality English

### Approach

- Writing-strategy principles
- Curated Nature/Nature Communications article patterns
- Phrase-level support from Academic Phrasebank

## Reading Papers (nature-reader)

### When to Use

- User asks to translate or read a paper
- Make 中英文对照/原文对照/全文翻译解读
- Extract figures or tables into the right positions
- Preserve figure/table placement near relevant prose
- Keep exact source anchors for every block

### Output

- Full-paper Chinese-English side-by-side readers
- Figure/table awareness
- Source-grounded Markdown

### Note

- Do not degrade into summary-only output unless user explicitly asks for a summary

## Reviewer Responses (nature-response)

### When to Use

- User provides reviewer comments, editor decision letters, revision notes, response drafts
- Asks how to respond to major/minor revision requests, rebuttal letters, response to reviewers, peer-review reports, 审稿意见回复, 逐点回复, 修回信, 大修回复, 小修回复, or how to respond to reviewer

## Writing Manuscripts (nature-writing)

### When to Use

- User wants to write or rebuild an abstract, introduction, results narrative, discussion, conclusion, title, or full manuscript argument rather than just polish finished prose

## Key Notes

- All skills follow Nature/CNS guidelines
- Chinese-English support where applicable
- Integration with arXiv, PubMed, CrossRef, Semantic Scholar
- Use individual skills for deep dives into specific tasks