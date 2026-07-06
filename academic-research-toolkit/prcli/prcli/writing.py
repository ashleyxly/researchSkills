"""
写作辅助模块 (nature-writing 集成)
"""
import re
from pathlib import Path
from typing import List, Dict, Any, Optional


def polish_text(text: str, style: str = "academic") -> str:
    """润色文本"""
    # 简单的润色规则
    polish_rules = [
        # 替换缩写
        (r"\bcan't\b", "cannot"),
        (r"\bwon't\b", "will not"),
        (r"\bain't\b", "is not"),
        (r"\bdon't\b", "do not"),
        (r"\bdoesn't\b", "does not"),
        (r"\bdidn't\b", "did not"),
        (r"\bhasn't\b", "has not"),
        (r"\bhaven't\b", "have not"),
        
        # 学术化表达
        (r"\ba lot of\b", "many"),
        (r"\blots of\b", "many"),
        (r"\bbig\b", "large"),
        (r"\bsmall\b", "minor"),
        (r"\bgood\b", "effective"),
        (r"\bbad\b", "ineffective"),
        (r"\bvery\b", "highly"),
        (r"\bpretty\b", "relatively"),
        
        # 被动语态
        (r"\bwe show\b", "it is shown"),
        (r"\bwe found\b", "it was found"),
        (r"\bwe conclude\b", "it is concluded"),
    ]
    
    result = text
    for pattern, replacement in polish_rules:
        result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
    
    return result


def generate_abstract_template(
    background: str = "",
    methods: str = "",
    results: str = "",
    conclusions: str = ""
) -> str:
    """生成摘要模板"""
    template = []
    template.append("# 摘要\n")
    
    if background:
        template.append(f"## 背景\n{background}\n")
    
    if methods:
        template.append(f"## 方法\n{methods}\n")
    
    if results:
        template.append(f"## 结果\n{results}\n")
    
    if conclusions:
        template.append(f"## 结论\n{conclusions}\n")
    
    return '\n'.join(template)


def generate_introduction_template(
    context: str = "",
    gap: str = "",
    approach: str = "",
    contributions: str = ""
) -> str:
    """生成引言模板"""
    template = []
    template.append("# 引言\n")
    
    if context:
        template.append(f"## 研究背景\n{context}\n")
    
    if gap:
        template.append(f"## 研究空白\n{gap}\n")
    
    if approach:
        template.append(f"## 本文方法\n{approach}\n")
    
    if contributions:
        template.append(f"## 主要贡献\n{contributions}\n")
    
    return '\n'.join(template)


def extract_key_sentences(text: str, num: int = 5) -> List[str]:
    """提取关键句子"""
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    # 简单打分：包含数字、关键词的句子更重要
    scored = []
    for s in sentences:
        score = 0
        if any(w in s.lower() for w in ['show', 'demonstrate', 'prove', 'find', 'result', 'method', 'propose', 'novel']):
            score += 2
        if any(c in s for c in '0123456789'):
            score += 1
        scored.append((score, s))
    
    scored.sort(reverse=True, key=lambda x: x[0])
    return [s for _, s in scored[:num]]


def check_plagiarism(text: str) -> Dict[str, Any]:
    """简单的原创性检查（占位）"""
    return {
        "status": "ok",
        "message": "完整的抄袭检查需要外部服务",
        "original_sections": extract_key_sentences(text, 3)
    }


def save_manuscript(sections: Dict[str, str], output_path: Path):
    """保存手稿"""
    content = []
    for title, section in sections.items():
        content.append(f"# {title}\n")
        content.append(section)
        content.append("\n")
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(content))
