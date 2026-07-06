import click
from prcli import __version__
from prcli.search import search_cmd
from prcli.reader import read_cmd
from prcli.citation import extract_citations, save_bibtex, load_bibtex
from prcli.writing import polish_text, generate_abstract_template
from prcli.figure import figure_audit_report


@click.group()
@click.version_option(__version__)
def main():
    """prcli - Paper CLI: Academic paper search, reading, and writing toolkit
    """
    pass


# 注册子命令
main.add_command(search_cmd, name="search")
main.add_command(read_cmd, name="read")


@main.command(name="cite")
@click.option("--text", "-t", help="文本内容")
@click.option("--file", "-f", type=click.Path(exists=True), help="输入文件")
@click.option("--output", "-o", type=click.Path(), help="输出BibTeX文件")
def cite_cmd(text, file, output):
    """引用管理
    
    \b
    示例:
      prcli cite --text "如[1]所示..."
      prcli cite --file paper.md --output refs.bib
    """
    content = ""
    if text:
        content = text
    elif file:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
    
    if not content:
        click.echo("请提供 --text 或 --file", err=True)
        return
    
    citations = extract_citations(content)
    click.echo(f"找到 {len(citations)} 个引用标记: {citations}")
    
    if output:
        # 生成样例 BibTeX
        sample_entries = [
            """@article{sample2025,
    title = {Sample Article},
    author = {Author, A and Author, B},
    journal = {Journal of Sample},
    year = {2025}
}"""
        ]
        save_bibtex(sample_entries, click.Path(output))
        click.echo(f"已保存到: {output}")


@main.command(name="write")
@click.option("--polish", "-p", is_flag=True, help="润色文本")
@click.option("--abstract", is_flag=True, help="生成摘要模板")
@click.option("--text", "-t", help="输入文本")
@click.option("--file", "-f", type=click.Path(exists=True), help="输入文件")
def write_cmd(polish, abstract, text, file):
    """写作辅助
    
    \b
    示例:
      prcli write --polish --text "我们做了实验..."
      prcli write --abstract
    """
    content = ""
    if text:
        content = text
    elif file:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
    
    if polish and content:
        result = polish_text(content)
        click.echo("润色结果:")
        click.echo(result)
    elif abstract:
        result = generate_abstract_template(
            background="[研究背景]",
            methods="[研究方法]",
            results="[研究结果]",
            conclusions="[结论]"
        )
        click.echo(result)
    else:
        click.echo("请指定操作")


@main.command(name="figure")
@click.option("--audit", is_flag=True, help="审计图表")
@click.option("--file", "-f", type=click.Path(exists=True), help="输入文件")
def figure_cmd(audit, file):
    """图表处理
    
    \b
    示例:
      prcli figure --audit --file paper.md
    """
    if audit:
        content = ""
        if file:
            with open(file, 'r', encoding='utf-8') as f:
                content = f.read()
        
        # 生成简单的审计报告
        figs = extract_citations(content) if content else []
        report = figure_audit_report([])
        click.echo(report)


@main.command(name="feishu")
@click.option("--send", "-s", help="发送内容")
@click.option("--create-doc", "-d", help="创建文档")
@click.option("--title", "-t", help="文档标题")
@click.option("--file", "-f", type=click.Path(exists=True), help="文件路径")
def feishu_cmd(send, create_doc, title, file):
    """飞书集成
    
    \b
    示例:
      prcli feishu --send "消息内容"
      prcli feishu --create-doc --title "文档标题" --file paper.md
    """
    click.echo("飞书功能需要 lark-cli，请先配置")
    click.echo("参见: https://github.com/larksuite/lark-cli")


if __name__ == "__main__":
    main()
