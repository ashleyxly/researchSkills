"""
图表处理模块 (nature-figure 集成)
"""
from pathlib import Path
from typing import List, Dict, Any, Optional
import re


def extract_figures_from_text(text: str) -> List[Dict[str, Any]]:
    """从文本中提取图表引用"""
    figures = []
    
    # 匹配 Figure 1, Figure 1a, Fig. 2, etc.
    fig_pattern = r'(?:Figure|Fig\.)\s*(\d+[a-zA-Z]?)'
    matches = re.finditer(fig_pattern, text, re.IGNORECASE)
    
    for match in matches:
        figures.append({
            'id': match.group(1),
            'type': 'figure',
            'position': match.start()
        })
    
    # 匹配 Table 1, Table 2, etc.
    table_pattern = r'Table\s*(\d+[a-zA-Z]?)'
    matches = re.finditer(table_pattern, text, re.IGNORECASE)
    
    for match in matches:
        figures.append({
            'id': match.group(1),
            'type': 'table',
            'position': match.start()
        })
    
    return sorted(figures, key=lambda x: x['position'])


def extract_figure_captions(text: str) -> List[Dict[str, Any]]:
    """提取图标题"""
    captions = []
    
    # 匹配 Figure 1: Caption
    fig_cap_pattern = r'(?:Figure|Fig\.)\s*(\d+[a-zA-Z]?)\s*[.:]\s*(.*?)(?=\n(?:\s*[A-Z]|Figure|Fig\.|Table|$))'
    matches = re.finditer(fig_cap_pattern, text, re.DOTALL | re.IGNORECASE)
    
    for match in matches:
        captions.append({
            'id': match.group(1),
            'type': 'figure',
            'caption': match.group(2).strip()
        })
    
    # 匹配 Table 1: Caption
    table_cap_pattern = r'Table\s*(\d+[a-zA-Z]?)\s*[.:]\s*(.*?)(?=\n(?:\s*[A-Z]|Figure|Fig\.|Table|$))'
    matches = re.finditer(table_cap_pattern, text, re.DOTALL | re.IGNORECASE)
    
    for match in matches:
        captions.append({
            'id': match.group(1),
            'type': 'table',
            'caption': match.group(2).strip()
        })
    
    return captions


def generate_figure_markdown(
    fig_id: str,
    fig_type: str,
    caption: str = "",
    image_path: Optional[Path] = None,
    translation: Optional[str] = None
) -> str:
    """生成图表的 Markdown"""
    md = f'<a id="F{fig_id}"></a>\n'
    
    if fig_type == 'figure':
        md += f'### 图 {fig_id}'
    else:
        md += f'### 表 {fig_id}'
    
    if translation:
        md += f': {translation}\n'
    else:
        md += '\n'
    
    if image_path and image_path.exists():
        md += f'\n![图 {fig_id}]({image_path.name})\n'
    
    if caption:
        md += f'\n**原始图注**: {caption}\n'
    
    if translation:
        md += f'\n**中文图注**: {translation}\n'
    
    return md


def figure_audit_report(figures: List[Dict[str, Any]]) -> str:
    """生成图表审计报告（nature-figure风格）"""
    report = []
    report.append("# 图表审计报告\n")
    report.append("## 摘要\n")
    report.append(f"- 总图表数: {len(figures)}\n")
    
    fig_count = sum(1 for f in figures if f['type'] == 'figure')
    table_count = sum(1 for f in figures if f['type'] == 'table')
    
    report.append(f"- 图片数: {fig_count}\n")
    report.append(f"- 表格数: {table_count}\n\n")
    
    report.append("## 详细列表\n")
    for fig in figures:
        report.append(f"- [{fig['type'].upper()} {fig['id']}]\n")
    
    report.append("\n## 质量检查\n")
    report.append("- [ ] 所有图表都有引用\n")
    report.append("- [ ] 所有图表都有标题\n")
    report.append("- [ ] 图片分辨率足够\n")
    report.append("- [ ] 图表清晰度符合要求\n")
    
    return ''.join(report)
