# prcli Architecture Reference

Reference implementation from the prcli session (June 2026).

## Module Breakdown

### search.py
- arXiv integration using arxiv.Client()
- Keyword filtering for topics (MPC, etc.)
- Incremental search using last_run timestamp
- Markdown summary generation with core contributions

Key patterns:
```python
def search_papers(config, query, topic, paper_id, max_results):
    # Use arxiv.Search with id_list or query
    # Filter by keywords and date range
    # Generate markdown with extracted key points
```

### reader.py
- PDF text extraction with pdfplumber
- PDF image extraction with pypdf
- Block splitting with heading detection
- Section filtering (abstract, introduction, etc.)
- HTML preview generation
- Source map JSON output

Key patterns:
```python
def extract_text_from_pdf(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
```

### citation.py
- Citation pattern extraction ([1], [1-3], etc.)
- BibTeX generation and parsing
- Reference management utilities

### writing.py
- Text polishing (academic style)
- Template generation (abstract, introduction)
- Key sentence extraction

### figure.py
- Figure/table reference extraction
- Caption detection
- Audit report generation

### htmlgen.py
- Markdown to HTML conversion with markdown library
- Responsive CSS styling
- Table of contents, source anchors

### feishu.py
- lark-cli integration framework
- Message sending, document creation, file upload interfaces

## Configuration Pattern

Use YAML config with multi-path fallback:
```python
config_paths = [
    Path("./config.yaml"),
    Path.home() / ".prcli" / "config.yaml",
]
```

## Output Directory Pattern

Always create a complete artifact bundle:
- paper.md - main content with source anchors
- source_map.json - structured data
- translation_notes.md - notes
- assets/ - extracted media
- reader.html - HTML preview

## Key Dependencies Used

```
click>=8.0.0
arxiv>=1.4.0
pypdf>=6.0.0
pdfplumber>=0.11.0
pillow>=10.0.0
markdown>=3.0.0
pyyaml>=6.0.0
beautifulsoup4>=4.0.0
lxml>=5.0.0
```

## Conda Environment

Name: `nty-agent`
Python: 3.10
Purpose: Isolated academic tooling
