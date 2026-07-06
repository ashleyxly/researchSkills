---
name: integrated-academic-cli
description: Build integrated CLI tools for academic paper workflows (search, read, write, cite, figures) with nature-skills patterns and Feishu/Lark integration
tags: [cli, academic, paper, arxiv, lark, feishu, nature-skills]
related_skills: []
---

# Integrated Academic CLI Development

Build complete command-line tools for academic paper workflows, following nature-skills modular patterns.

## When to Use

When the user needs:
- A unified CLI for paper search, reading, writing, citation management
- Integration with arXiv, PDF processing, and Feishu/Lark
- A modular architecture following nature-skills patterns
- Conda environment isolation

## Project Structure Template

```
cli-name/
├── cli_package/
│   ├── __init__.py        # Version information
│   ├── cli.py             # Main Click entry point
│   ├── search.py          # Search module
│   ├── reader.py          # Reading/processing module
│   ├── citation.py        # Citation/reference module
│   ├── writing.py         # Writing assistance module
│   ├── figure.py          # Figure handling module
│   ├── platform.py        # Platform integration (Feishu/Lark/etc)
│   ├── htmlgen.py         # HTML preview generation
│   └── utils.py           # Shared utilities
├── config.yaml            # Configuration
├── requirements.txt       # Dependencies
├── setup.py              # Package setup (editable install)
└── README.md             # Documentation
```

## Core Implementation Pattern

### 1. Main CLI Entry (cli.py)

Use Click for command groups:

```python
import click
from package import __version__
from package.search import search_cmd
from package.reader import read_cmd

@click.group()
@click.version_option(__version__)
def main():
    """Tool description"""
    pass

main.add_command(search_cmd, name="search")
main.add_command(read_cmd, name="read")

if __name__ == "__main__":
    main()
```

### 2. Setup.py for Editable Install

```python
from setuptools import setup, find_packages

setup(
    name="cli-name",
    version=__version__,
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "click>=8.0.0",
        # Add other dependencies
    ],
    entry_points={
        "console_scripts": [
            "cli-name = package.cli:main",
        ],
    },
    python_requires=">=3.8",
)
```

### 3. Module Command Pattern

Each module implements a click.command:

```python
import click
from pathlib import Path

@click.command(name="module-name")
@click.option("--option1", help="Option description")
@click.argument("arg", required=False)
def module_cmd(option1, arg):
    """Command help
    
    \b
    Example:
      cli-name module-name --option1 value arg
    """
    # Implementation
```

## Recommended Dependencies

```
click>=8.0.0
pyyaml>=6.0.0
# PDF processing
pypdf>=6.0.0
pdfplumber>=0.11.0
pillow>=10.0.0
# arXiv
arxiv>=1.4.0
# Markdown/HTML
markdown>=3.0.0
beautifulsoup4>=4.0.0
lxml>=5.0.0
```

## Nature-Skills Module Mapping

| Nature Skill | CLI Module | Purpose |
|--------------|------------|---------|
| nature-reader | reader.py | Paper reading, PDF extraction, translation |
| nature-academic-search | search.py | Paper search, arXiv integration |
| nature-citation | citation.py | Reference management, BibTeX handling |
| nature-writing | writing.py | Writing assistance, polishing, templates |
| nature-figure | figure.py | Figure extraction, placement, audit |
| (platform) | feishu.py / lark.py | Lark/Feishu integration |

## Output Artifact Pattern

For paper reading modules, generate a complete output directory:

```
output-dir/
├── paper.md              # Main reading document with source anchors
├── source_map.json       # Structured source mapping
├── translation_notes.md  # Translation notes and terminology
├── reader.html           # HTML preview (optional)
└── assets/               # Extracted figures, images, etc.
```

## Source Anchor System

Each content block gets a stable ID for reference:

```markdown
<a id="S001"></a>
**Source**: p.1 S001

**Original**: [original text]

**中文**: [translation]
```

## Conda Environment Setup

Create dedicated environments:

```bash
# Create environment
conda create -n env-name python=3.10 -y
conda activate env-name

# Install in editable mode
cd project-dir
pip install -e .
```

## User-Specific Conventions (from session)

- Working directory: `/home/yutong_wu/tianyuan_nie`
- Feishu/Lark as primary messaging platform
- nature-skills cloned locally for reference patterns
- Prefers conda environment isolation
- Focus on MPC/PPML/secure computation research
- **Prefers step-by-step task execution**: When working on complex tasks (like refactoring a module), break it into small, verifiable steps with clear checkpoints and user confirmation between steps
- **Avoids overly long responses**: Keep responses concise to prevent "Response truncated due to output length limit" errors
- **Explicit step splitting for large content additions**: When adding large content (like a comprehensive academic vocabulary dictionary), split it into multiple small chunks (e.g., vocabulary by category: computer science, cryptography, AI) rather than trying to add it all in one go
- **When user says "又limit了" or mentions response truncation**: Immediately pause, acknowledge the issue, and propose splitting the next step into even smaller chunks

## Pitfalls

1. Don't forget to include all new modules in setup.py find_packages()
2. PDF extraction libraries may require additional system dependencies
3. Keep Click help text concise but include examples with `\\b` formatting
4. Always test in the target conda environment before delivery
5. **Never use overly broad regex substitutions for code updates**: When writing scripts to update Python modules (like `update_reader.py`), avoid greedy `re.DOTALL` patterns that match too much (e.g., `r'def translate_text\\(.*?\\):.*?(?=\\n\\S|\\Z)'`). This can accidentally delete important functions that come after the target function. Use more precise matching, AST manipulation, or backup files first.
6. **Avoid `&&` chaining in `terminal` tool calls**: The `terminal` tool can have syntax issues with `&&`. Instead, use `execute_code` for multi-step shell commands, or split into separate `terminal` calls.
7. **Be mindful of response length limits**: When working with the agent, avoid overly long responses (combining too much tool output and thinking) to prevent "Response truncated due to output length limit" errors. Keep each step focused and concise.
8. **Use todo lists for complex multi-step tasks**: When refactoring, building, or debugging a complex system, create a todo list first to track progress through small, verifiable steps, and get user confirmation at key checkpoints.
9. **Split large content additions into multiple chunks**: When adding large dictionaries, configuration files, or code sections (like a comprehensive academic vocabulary), split them by logical category (e.g., computer science terms, cryptography terms, AI terms) rather than trying to add everything at once. This avoids hitting response length limits and makes each step verifiable.

## References

- templates/prcli-project/ - Complete project template from this session
- references/arxiv-integration.md - arXiv API usage patterns
- references/pdf-processing.md - PDF extraction techniques
- references/broken-update-reader-example.md - Example of what NOT to do when updating Python modules with regex
