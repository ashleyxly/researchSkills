"""
引用管理模块 (nature-citation 集成)
"""
import re
from pathlib import Path
from typing import List, Dict, Any, Optional


def extract_citations(text: str) -> List[str]:
    """从文本中提取引用标记"""
    # 匹配 [1], [1,2], [1-3] 等格式
    pattern = r'\[(\d+(?:[,-]\s*\d+)*)\]'
    matches = re.findall(pattern, text)
    return matches


def parse_citation_ids(citation_str: str) -> List[int]:
    """解析引用 ID"""
    ids = []
    parts = citation_str.split(',')
    
    for part in parts:
        part = part.strip()
        if '-' in part:
            # 范围引用
            start, end = part.split('-', 1)
            try:
                start_id = int(start.strip())
                end_id = int(end.strip())
                ids.extend(range(start_id, end_id + 1))
            except ValueError:
                pass
        else:
            # 单个引用
            try:
                ids.append(int(part))
            except ValueError:
                pass
    
    return sorted(list(set(ids)))


def generate_bibtex_entry(
    title: str,
    authors: List[str],
    year: Optional[int] = None,
    journal: Optional[str] = None,
    arxiv_id: Optional[str] = None
) -> str:
    """生成 BibTeX 条目"""
    cite_key = f"{authors[0].split()[-1].lower()}{year or '2025'}"
    author_str = " and ".join(authors)
    
    if arxiv_id:
        return f"""@article{{{cite_key},
    title = {{{title}}},
    author = {{{author_str}}},
    journal = {{arXiv preprint arXiv:{arxiv_id}}},
    year = {{{year or '2025'}}}
}}"""
    else:
        return f"""@article{{{cite_key},
    title = {{{title}}},
    author = {{{author_str}}},
    journal = {{{journal or 'Journal'}}},
    year = {{{year or '2025'}}}
}}"""


def save_bibtex(bibtex_entries: List[str], output_path: Path):
    """保存 BibTeX 文件"""
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n\n'.join(bibtex_entries))


def load_bibtex(input_path: Path) -> List[str]:
    """加载 BibTeX 文件"""
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 简单解析
    entries = []
    current_entry = []
    brace_count = 0
    
    for line in content.split('\n'):
        line_stripped = line.strip()
        if line_stripped.startswith('@'):
            if current_entry:
                entries.append('\n'.join(current_entry))
            current_entry = [line]
            brace_count = line.count('{') - line.count('}')
        elif current_entry:
            current_entry.append(line)
            brace_count += line.count('{') - line.count('}')
            if brace_count == 0:
                entries.append('\n'.join(current_entry))
                current_entry = []
    
    if current_entry:
        entries.append('\n'.join(current_entry))
    
    return entries
