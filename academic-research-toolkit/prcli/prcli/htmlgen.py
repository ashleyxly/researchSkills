"""
HTML 预览生成模块
"""
import markdown
from pathlib import Path
from typing import List, Dict, Any


def generate_html_from_markdown(
    md_path: Path,
    output_path: Path,
    title: str = "论文阅读"
) -> Path:
    """从 Markdown 生成 HTML"""
    with open(md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # 转换为 HTML
    html_content = markdown.markdown(
        md_content,
        extensions=['tables', 'fenced_code', 'toc']
    )
    
    # 生成完整的 HTML
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 900px;
            margin: 0 auto;
            padding: 20px;
            background: #f5f5f5;
        }}
        .container {{
            background: white;
            padding: 40px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1, h2, h3, h4, h5, h6 {{
            margin-top: 1.5em;
            margin-bottom: 0.5em;
            color: #2c3e50;
        }}
        h1 {{
            font-size: 2em;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
        }}
        h2 {{
            font-size: 1.5em;
            border-bottom: 1px solid #eee;
            padding-bottom: 8px;
        }}
        p {{
            margin-bottom: 1em;
            text-align: justify;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 1em 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 8px 12px;
            text-align: left;
        }}
        th {{
            background: #f8f9fa;
            font-weight: 600;
        }}
        code {{
            background: #f4f4f4;
            padding: 2px 6px;
            border-radius: 4px;
            font-family: 'Courier New', monospace;
        }}
        pre {{
            background: #2d2d2d;
            color: #f8f8f2;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
            margin: 1em 0;
        }}
        pre code {{
            background: none;
            padding: 0;
            color: inherit;
        }}
        a {{
            color: #3498db;
            text-decoration: none;
        }}
        a:hover {{
            text-decoration: underline;
        }}
        img {{
            max-width: 100%;
            height: auto;
            border-radius: 4px;
            margin: 1em 0;
        }}
        blockquote {{
            border-left: 4px solid #3498db;
            padding-left: 15px;
            margin: 1em 0;
            color: #666;
            font-style: italic;
        }}
        ul, ol {{
            margin: 1em 0;
            padding-left: 2em;
        }}
        li {{
            margin-bottom: 0.5em;
        }}
        .anchor {{
            color: #999;
            font-size: 0.8em;
            text-decoration: none;
            margin-left: 10px;
        }}
        .source-note {{
            background: #fff3cd;
            border: 1px solid #ffc107;
            padding: 10px;
            border-radius: 4px;
            margin: 1em 0;
            font-size: 0.9em;
        }}
        .bilingual {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin: 1em 0;
            padding: 15px;
            background: #f8f9fa;
            border-radius: 4px;
        }}
        @media (max-width: 768px) {{
            .bilingual {{
                grid-template-columns: 1fr;
            }}
            body {{
                padding: 10px;
            }}
            .container {{
                padding: 20px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        {html_content}
    </div>
</body>
</html>"""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(full_html)
    
    return output_path


def generate_reader_html(
    output_dir: Path,
    paper_info: Dict[str, Any] = None,
    title: str = "论文阅读"
) -> Path:
    """生成阅读器 HTML"""
    md_path = output_dir / "paper.md"
    html_path = output_dir / "reader.html"
    
    if not md_path.exists():
        raise FileNotFoundError(f"Markdown file not found: {md_path}")
    
    return generate_html_from_markdown(md_path, html_path, title)
