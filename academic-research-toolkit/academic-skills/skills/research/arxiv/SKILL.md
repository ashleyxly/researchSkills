---
name: arxiv
description: "Search arXiv papers by keyword, author, category, or ID."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Research, Arxiv, Papers, Academic, Science, API]
    related_skills: [ocr-and-documents]
---

# arXiv Research

Search and retrieve academic papers from arXiv via their free REST API. No API key, no dependencies — just curl.

## Quick Reference

| Action | Command |
|--------|---------|
| Search papers | `curl "https://export.arxiv.org/api/query?search_query=all:QUERY&max_results=5"` |
| Get specific paper | `curl "https://export.arxiv.org/api/query?id_list=2402.03300"` |
| Read abstract (web) | `web_extract(urls=["https://arxiv.org/abs/2402.03300"])` |
| Read full paper (PDF) | `web_extract(urls=["https://arxiv.org/pdf/2402.03300"])` |

## Searching Papers

The API returns Atom XML. Parse with `grep`/`sed` or pipe through `python3` for clean output.

### Basic search

```bash
curl -s "https://export.arxiv.org/api/query?search_query=all:GRPO+reinforcement+learning&max_results=5"
```

### Clean output (parse XML to readable format)

```bash
curl -s "https://export.arxiv.org/api/query?search_query=all:GRPO+reinforcement+learning&max_results=5&sortBy=submittedDate&sortOrder=descending" | python3 -c "
import sys, xml.etree.ElementTree as ET
ns = {'a': 'http://www.w3.org/2005/Atom'}
root = ET.parse(sys.stdin).getroot()
for i, entry in enumerate(root.findall('a:entry', ns)):
    title = entry.find('a:title', ns).text.strip().replace('\n', ' ')
    arxiv_id = entry.find('a:id', ns).text.strip().split('/abs/')[-1]
    published = entry.find('a:published', ns).text[:10]
    authors = ', '.join(a.find('a:name', ns).text for a in entry.findall('a:author', ns))
    summary = entry.find('a:summary', ns).text.strip()[:200]
    cats = ', '.join(c.get('term') for c in entry.findall('a:category', ns))
    print(f'{i+1}. [{arxiv_id}] {title}')
    print(f'   Authors: {authors}')
    print(f'   Published: {published} | Categories: {cats}')
    print(f'   Abstract: {summary}...')
    print(f'   PDF: https://arxiv.org/pdf/{arxiv_id}')
    print()
"
```

## Search Query Syntax

| Prefix | Searches | Example |
|--------|----------|---------|
| `all:` | All fields | `all:transformer+attention` |
| `ti:` | Title | `ti:large+language+models` |
| `au:` | Author | `au:vaswani` |
| `abs:` | Abstract | `abs:reinforcement+learning` |
| `cat:` | Category | `cat:cs.AI` |
| `co:` | Comment | `co:accepted+NeurIPS` |

### Boolean operators

```
# AND (default when using +)
search_query=all:transformer+attention

# OR
search_query=all:GPT+OR+all:BERT

# AND NOT
search_query=all:language+model+ANDNOT+all:vision

# Exact phrase
search_query=ti:"chain+of+thought"

# Combined
search_query=au:hinton+AND+cat:cs.LG
```

## Sort and Pagination

| Parameter | Options |
|-----------|---------|
| `sortBy` | `relevance`, `lastUpdatedDate`, `submittedDate` |
| `sortOrder` | `ascending`, `descending` |
| `start` | Result offset (0-based) |
| `max_results` | Number of results (default 10, max 30000) |

```bash
# Latest 10 papers in cs.AI
curl -s "https://export.arxiv.org/api/query?search_query=cat:cs.AI&sortBy=submittedDate&sortOrder=descending&max_results=10"
```

## Fetching Specific Papers

```bash
# By arXiv ID
curl -s "https://export.arxiv.org/api/query?id_list=2402.03300"

# Multiple papers
curl -s "https://export.arxiv.org/api/query?id_list=2402.03300,2401.12345,2403.00001"
```

## BibTeX Generation

After fetching metadata for a paper, generate a BibTeX entry:

{% raw %}
```bash
curl -s "https://export.arxiv.org/api/query?id_list=1706.03762" | python3 -c "
import sys, xml.etree.ElementTree as ET
ns = {'a': 'http://www.w3.org/2005/Atom', 'arxiv': 'http://arxiv.org/schemas/atom'}
root = ET.parse(sys.stdin).getroot()
entry = root.find('a:entry', ns)
if entry is None: sys.exit('Paper not found')
title = entry.find('a:title', ns).text.strip().replace('\n', ' ')
authors = ' and '.join(a.find('a:name', ns).text for a in entry.findall('a:author', ns))
year = entry.find('a:published', ns).text[:4]
raw_id = entry.find('a:id', ns).text.strip().split('/abs/')[-1]
cat = entry.find('arxiv:primary_category', ns)
primary = cat.get('term') if cat is not None else 'cs.LG'
last_name = entry.find('a:author', ns).find('a:name', ns).text.split()[-1]
print(f'@article{{{last_name}{year}_{raw_id.replace(\".\", \"\")},')
print(f'  title     = {{{title}}},')
print(f'  author    = {{{authors}}},')
print(f'  year      = {{{year}}},')
print(f'  eprint    = {{{raw_id}}},')
print(f'  archivePrefix = {{arXiv}},')
print(f'  primaryClass  = {{{primary}}},')
print(f'  url       = {{https://arxiv.org/abs/{raw_id}}}')
print('}')
"
```
{% endraw %}

## Reading Paper Content

After finding a paper, read it:

```
# Abstract page (fast, metadata + abstract)
web_extract(urls=["https://arxiv.org/abs/2402.03300"])

# Full paper (PDF → markdown via Firecrawl)
web_extract(urls=["https://arxiv.org/pdf/2402.03300"])
```

For local PDF processing, see the `ocr-and-documents` skill.

## Common Categories

| Category | Field |
|----------|-------|
| `cs.AI` | Artificial Intelligence |
| `cs.CL` | Computation and Language (NLP) |
| `cs.CV` | Computer Vision |
| `cs.LG` | Machine Learning |
| `cs.CR` | Cryptography and Security |
| `stat.ML` | Machine Learning (Statistics) |
| `math.OC` | Optimization and Control |
| `physics.comp-ph` | Computational Physics |

Full list: https://arxiv.org/category_taxonomy

## Helper Script

The `scripts/search_arxiv.py` script handles XML parsing and provides clean output:

```bash
python scripts/search_arxiv.py "GRPO reinforcement learning"
python scripts/search_arxiv.py "transformer attention" --max 10 --sort date
python scripts/search_arxiv.py --author "Yann LeCun" --max 5
python scripts/search_arxiv.py --category cs.AI --sort date
python scripts/search_arxiv.py --id 2402.03300
python scripts/search_arxiv.py --id 2402.03300,2401.12345
```

No dependencies — uses only Python stdlib.

---

## Semantic Scholar (Citations, Related Papers, Author Profiles)

arXiv doesn't provide citation data or recommendations. Use the **Semantic Scholar API** for that — free, no key needed for basic use (1 req/sec), returns JSON.

### Get paper details + citations

```bash
# By arXiv ID
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2402.03300?fields=title,authors,citationCount,referenceCount,influentialCitationCount,year,abstract" | python3 -m json.tool

# By Semantic Scholar paper ID or DOI
curl -s "https://api.semanticscholar.org/graph/v1/paper/DOI:10.1234/example?fields=title,citationCount"
```

### Get citations OF a paper (who cited it)

```bash
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2402.03300/citations?fields=title,authors,year,citationCount&limit=10" | python3 -m json.tool
```

### Get references FROM a paper (what it cites)

```bash
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2402.03300/references?fields=title,authors,year,citationCount&limit=10" | python3 -m json.tool
```

### Search papers (alternative to arXiv search, returns JSON)

```bash
curl -s "https://api.semanticscholar.org/graph/v1/paper/search?query=GRPO+reinforcement+learning&limit=5&fields=title,authors,year,citationCount,externalIds" | python3 -m json.tool
```

### Get paper recommendations

```bash
curl -s -X POST "https://api.semanticscholar.org/recommendations/v1/papers/" \
  -H "Content-Type: application/json" \
  -d '{"positivePaperIds": ["arXiv:2402.03300"], "negativePaperIds": []}' | python3 -m json.tool
```

### Author profile

```bash
curl -s "https://api.semanticscholar.org/graph/v1/author/search?query=Yann+LeCun&fields=name,hIndex,citationCount,paperCount" | python3 -m json.tool
```

### Useful Semantic Scholar fields

`title`, `authors`, `year`, `abstract`, `citationCount`, `referenceCount`, `influentialCitationCount`, `isOpenAccess`, `openAccessPdf`, `fieldsOfStudy`, `publicationVenue`, `externalIds` (contains arXiv ID, DOI, etc.)

---

## Complete Research Workflow

1. **Discover**: `python scripts/search_arxiv.py "your topic" --sort date --max 10`
2. **Assess impact**: `curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:ID?fields=citationCount,influentialCitationCount"`
3. **Read abstract**: `web_extract(urls=["https://arxiv.org/abs/ID"])`
4. **Read full paper**: `web_extract(urls=["https://arxiv.org/pdf/ID"])`
5. **Find related work**: `curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:ID/references?fields=title,citationCount&limit=20"`
6. **Get recommendations**: POST to Semantic Scholar recommendations endpoint
7. **Track authors**: `curl -s "https://api.semanticscholar.org/graph/v1/author/search?query=NAME"`

## Rate Limits

| API | Rate | Auth |
|-----|------|------|
| arXiv | ~1 req / 3 seconds | None needed |
| Semantic Scholar | 1 req / second | None (100/sec with API key) |

## Notes

- arXiv returns Atom XML — use the helper script or parsing snippet for clean output
- Semantic Scholar returns JSON — pipe through `python3 -m json.tool` for readability
- arXiv IDs: old format (`hep-th/0601001`) vs new (`2402.03300`)
- PDF: `https://arxiv.org/pdf/{id}` — Abstract: `https://arxiv.org/abs/{id}`
- HTML (when available): `https://arxiv.org/html/{id}`
- For local PDF processing, see the `ocr-and-documents` skill

## ID Versioning

- `arxiv.org/abs/1706.03762` always resolves to the **latest** version
- `arxiv.org/abs/1706.03762v1` points to a **specific** immutable version
- When generating citations, preserve the version suffix you actually read to prevent citation drift (a later version may substantially change content)
- The API `<id>` field returns the versioned URL (e.g., `http://arxiv.org/abs/1706.03762v7`)

## Withdrawn Papers

Papers can be withdrawn after submission. When this happens:
- The `<summary>` field contains a withdrawal notice (look for "withdrawn" or "retracted")
- Metadata fields may be incomplete
- Always check the summary before treating a result as a valid paper

---

## Weekly Automated Search Workflow

Automate searching, downloading, and summarizing arXiv papers on a schedule with incremental search (only fetch new papers since last run).

### Core Concepts
- **Incremental Search**: Track last run time to only fetch new papers
- **Scheduled Tasks**: Use cron or Hermes' `cronjob` tool for periodic execution
- **Fixed Working Directory**: Organize papers and logs in a dedicated directory

### Setup & Dependencies
```bash
pip install arxiv
```

### Time Range Calculation
```python
import os
import datetime

def get_time_range(last_run_file, default_days=7):
    """Get search time range"""
    if os.path.exists(last_run_file):
        with open(last_run_file, "r") as f:
            last_run_str = f.read().strip()
        try:
            last_run = datetime.datetime.fromisoformat(last_run_str)
            return last_run, datetime.datetime.now(), False
        except:
            pass
    
    # First run: default past N days
    start_date = datetime.datetime.now() - datetime.timedelta(days=default_days)
    return start_date, datetime.datetime.now(), True

def update_last_run(last_run_file):
    """Update last run time"""
    os.makedirs(os.path.dirname(last_run_file), exist_ok=True)
    with open(last_run_file, "w") as f:
        f.write(datetime.datetime.now().isoformat())
```

### arXiv API Search (v4.x API)
```python
import arxiv

def search_papers(query, start_date, end_date, max_results=50, client=None):
    """Search arXiv papers using v4.x API"""
    # Create client if not provided
    if client is None:
        client = arxiv.Client()
    
    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.SubmittedDate,
        sort_order=arxiv.SortOrder.Descending
    )
    
    try:
        all_papers = list(client.results(search))
    except Exception as e:
        print(f"Search error: {e}")
        print("Returning empty list")
        return []
    
    # Filter by time
    filtered_papers = []
    for paper in all_papers:
        paper_date = paper.published.replace(tzinfo=None)
        if start_date <= paper_date <= end_date:
            filtered_papers.append(paper)
    
    return filtered_papers
```

### Generate Summary Document
```python
def generate_summary(papers, output_dir, start_date, end_date, is_first):
    """Generate Markdown summary document"""
    date_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    md_content = f"# arXiv Paper Weekly Report - {date_str}\n\n"
    md_content += "## 📊 Statistics\n"
    md_content += f"- Collection Time: {date_str}\n"
    md_content += f"- Paper Count: {len(papers)}\n"
    md_content += f"- Time Range: {start_date} to {end_date}\n"
    md_content += f"- First Run: {'Yes' if is_first else 'No'}\n\n"
    md_content += "---\n\n"
    md_content += "## 📄 Paper List\n\n"
    
    for i, paper in enumerate(papers, 1):
        md_content += f"### {i}. [{paper.title}]({paper.entry_id})\n\n"
        md_content += f"- **arXiv ID**: {paper.get_short_id()}\n"
        md_content += f"- **Authors**: {', '.join([a.name for a in paper.authors])}\n"
        md_content += f"- **Submitted**: {paper.published.strftime('%Y-%m-%d')}\n"
        md_content += f"- **Categories**: {', '.join(paper.categories)}\n\n"
        md_content += "**Abstract**:\n"
        md_content += f"{paper.summary}\n\n"
        md_content += "---\n\n"
    
    summary_path = os.path.join(output_dir, "summary.md")
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    
    return summary_path
```

### Download Papers
```python
def download_papers(papers, output_dir, client=None):
    """Download paper PDFs using v4.x API"""
    if client is None:
        client = arxiv.Client()
    
    for paper in papers:
        pdf_path = os.path.join(output_dir, f"{paper.get_short_id()}.pdf")
        if not os.path.exists(pdf_path):
            try:
                client.download_pdf(paper, filename=pdf_path)
                print(f"✓ {paper.title[:50]}...")
            except Exception as e:
                print(f"✗ Download failed: {e}")
```

### Scheduled Task Setup

#### Option 1: Hermes `cronjob` Tool (Recommended)
```bash
# Create weekly task (Saturday 9:00 AM)
cronjob action=create \
  name=arxiv-weekly-search \
  schedule="0 9 * * 6" \
  prompt="Run the arXiv weekly search script in your project directory, read the latest summary.md, and send it to this session." \
  deliver="origin"

# List jobs
cronjob action=list

# Run immediately
cronjob action=run job_id=<job_id>

# Pause/resume/remove
cronjob action=pause job_id=<job_id>
cronjob action=resume job_id=<job_id>
cronjob action=remove job_id=<job_id>
```

#### Option 2: Manual Crontab
```bash
#!/bin/bash
# arXiv search wrapper script
SCRIPT_DIR="/path/to/your/project"
cd "$SCRIPT_DIR" || exit 1

PYTHON_SCRIPT="${SCRIPT_DIR}/arxiv_search.py"
LOG_FILE="${SCRIPT_DIR}/paper/search.log"

case "$1" in
    --now)
        echo "Running now..."
        python3 "$PYTHON_SCRIPT" 2>&1 | tee -a "$LOG_FILE"
        ;;
    --setup-cron)
        echo "Setting up weekly cron (Saturday 9:00 AM)..."
        if crontab -l 2>/dev/null | grep -q "arxiv_search.py"; then
            crontab -l 2>/dev/null | grep -v "arxiv_search.py" | crontab -
        fi
        (crontab -l 2>/dev/null; echo "0 9 * * 6 cd ${SCRIPT_DIR} && python3 ${PYTHON_SCRIPT} >> ${LOG_FILE} 2>&1") | crontab -
        echo "Cron job set up"
        ;;
    --remove-cron)
        echo "Removing cron job..."
        crontab -l 2>/dev/null | grep -v "arxiv_search.py" | crontab -
        ;;
    --status)
        echo "=== Cron Jobs ==="
        crontab -l 2>/dev/null || echo "None"
        echo -e "\n=== Last Run Time ==="
        if [ -f "${SCRIPT_DIR}/paper/.last_run" ]; then
            cat "${SCRIPT_DIR}/paper/.last_run"
        else
            echo "Never run"
        fi
        ;;
    *)
        echo "Usage: $0 [--now | --setup-cron | --remove-cron | --status]"
        ;;
esac
```

### Folder Structure
```
project/
├── arxiv_search.py       # Main Python script
├── arxiv_search.sh       # Shell wrapper
└── paper/
    ├── .last_run        # Last run time
    ├── search.log       # Log file
    ├── 20250519_090000/ # Run results
    │   ├── summary.md
    │   └── *.pdf
    └── ...
```

### Notes & Common Issues
1. Set working directory correctly
2. **arXiv API v4.x Change**: Must use `arxiv.Client()` pattern, not direct `search.results()`
3. **Rate Limits**: arXiv may return HTTP 429, handle exceptions and use reasonable `max_results` (≤50)
4. Ensure write permissions
5. Incremental search uses `.last_run` file
6. PDF download is optional (user preference may disable it)
7. Use a dedicated Conda environment for dependencies if needed
8. For MPC (Multi-Party Computation) research, use this query:
   ```python
   query = "(ti:\"multi-party computation\" OR abs:\"multi-party computation\" OR ti:\"MPC\" OR abs:\"MPC\" OR ti:\"secure training\" OR abs:\"secure training\" OR ti:\"secure inference\" OR abs:\"secure inference\" OR ti:\"privacy-preserving\" OR abs:\"privacy-preserving\" OR ti:\"homomorphic encryption\" OR abs:\"homomorphic encryption\" OR ti:\"zero-knowledge\" OR abs:\"zero-knowledge\" OR ti:\"secret sharing\" OR abs:\"secret sharing\")"
   ```
