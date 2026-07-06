import arxiv
import datetime
import os
import json
import re
import click
from pathlib import Path
from typing import List, Dict
from prcli.utils import get_config, ensure_dir


def get_time_range(config, last_7_days=False):
    """获取搜索时间范围"""
    last_run_file = Path(config["arxiv"]["last_run_file"])

    if last_7_days:
        seven_days_ago = datetime.datetime.now() - datetime.timedelta(days=7)
        return seven_days_ago, datetime.datetime.now(), True

    if last_run_file.exists():
        with open(last_run_file, "r") as f:
            last_run_str = f.read().strip()
        try:
            last_run = datetime.datetime.fromisoformat(last_run_str)
            return last_run, datetime.datetime.now(), False
        except Exception as e:
            click.echo(f"读取上次运行时间失败: {e}, 使用默认范围", err=True)

    # 默认过去7天
    seven_days_ago = datetime.datetime.now() - datetime.timedelta(days=7)
    return seven_days_ago, datetime.datetime.now(), True


def update_last_run(config):
    """更新上次运行时间"""
    last_run_file = Path(config["arxiv"]["last_run_file"])
    ensure_dir(last_run_file.parent)
    with open(last_run_file, "w") as f:
        f.write(datetime.datetime.now().isoformat())


def extract_key_points(abstract: str, title: str) -> Dict[str, List[str]]:
    """从摘要和标题中提取关键点和贡献"""
    points = {
        "core_contributions": [],
        "methods": [],
        "results": []
    }

    # 提取可能包含贡献的句子
    contribution_keywords = [
        "propose", "proposes", "proposed", "introduce", "introduces",
        "present", "presents", "provide", "provides", "develop",
        "develops", "designed", "design", "method", "approach",
        "algorithm", "framework", "contribution", "contributions"
    ]

    # 分割摘要为句子
    sentences = re.split(r'[.!?]+', abstract)

    for sentence in sentences:
        sentence = sentence.strip()
        if len(sentence) < 20:
            continue

        sentence_lower = sentence.lower()

        # 找包含贡献关键词的句子
        for keyword in contribution_keywords:
            if keyword in sentence_lower:
                if len(sentence) > 500:
                    sentence = sentence[:500] + "..."
                points["core_contributions"].append(sentence)
                break

        # 找方法相关句子
        if any(word in sentence_lower for word in ["using", "based on", "with", "we use"]):
            if "method" in sentence_lower or "approach" in sentence_lower:
                points["methods"].append(sentence)

    # 如果没有提取到贡献，使用摘要的前几句
    if not points["core_contributions"]:
        for i, sentence in enumerate(sentences[:3]):
            if len(sentence.strip()) > 50:
                points["core_contributions"].append(sentence.strip())

    return points


def get_keywords(config, topic):
    """获取主题对应的关键词"""
    keywords = config["arxiv"].get("keywords", {})
    if topic and topic in keywords:
        return keywords[topic]
    return []


def search_papers(config, query=None, topic=None, paper_id=None, max_results=100, start_date=None, end_date=None):
    """搜索论文"""
    if paper_id:
        # 搜索指定ID
        client = arxiv.Client()
        search = arxiv.Search(id_list=[paper_id])
        try:
            return list(client.results(search))
        except Exception as e:
            click.echo(f"搜索出错: {e}", err=True)
            return []

    # 构建查询
    if not query:
        query = config["arxiv"]["default_query"]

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
        click.echo(f"搜索出错: {e}", err=True)
        return []

    # 过滤
    filtered_papers = []
    topic_keywords = get_keywords(config, topic)

    for paper in all_papers:
        # 时间过滤
        if start_date and end_date:
            paper_date = paper.published.replace(tzinfo=None)
            if not (start_date <= paper_date <= end_date):
                continue

        # 关键词过滤
        if topic_keywords:
            title_lower = paper.title.lower()
            abstract_lower = paper.summary.lower()
            is_relevant = False
            for keyword in topic_keywords:
                keyword_lower = keyword.lower()
                if keyword_lower in title_lower or keyword_lower in abstract_lower:
                    is_relevant = True
                    break
            if not is_relevant:
                continue

        filtered_papers.append(paper)

    return filtered_papers


def generate_summary(papers: List, output_dir: str, start_date: datetime.datetime, end_date: datetime.datetime, is_first: bool):
    """生成Markdown总结文档"""
    output_path = Path(output_dir)
    ensure_dir(output_path)

    date_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    md_content = f"# arXiv 相关论文周报 - {date_str}\n\n"
    md_content += "## 📊 统计信息\n"
    md_content += f"- 搜集时间: {date_str}\n"
    md_content += f"- 论文数量: {len(papers)}\n"
    md_content += f"- 时间范围: {start_date.strftime('%Y-%m-%d %H:%M:%S')} 至 {end_date.strftime('%Y-%m-%d %H:%M:%S')}\n"
    md_content += f"- 是否首次运行: {'是' if is_first else '否'}\n\n"
    md_content += "---\n\n"
    md_content += "## 📄 论文列表\n\n"

    if not papers:
        md_content += "本周没有找到相关论文。\n\n"
    else:
        for i, paper in enumerate(papers, 1):
            md_content += f"### {i}. [{paper.title}]({paper.entry_id})\n\n"
            md_content += f"- **arXiv ID**: {paper.get_short_id()}\n"
            md_content += f"- **作者**: {', '.join([author.name for author in paper.authors])}\n"
            md_content += f"- **提交时间**: {paper.published.strftime('%Y-%m-%d')}\n"
            md_content += f"- **分类**: {', '.join(paper.categories)}\n\n"

            # 提取关键点
            key_points = extract_key_points(paper.summary, paper.title)

            md_content += "**核心贡献**:\n"
            if key_points["core_contributions"]:
                for point in key_points["core_contributions"]:
                    md_content += f"- {point}\n"
            else:
                md_content += "- 需要进一步阅读\n"

            md_content += "\n**摘要**:\n"
            md_content += f"{paper.summary}\n\n"
            md_content += "---\n\n"

    # 写入文件
    summary_file = output_path / "summary.md"
    with open(summary_file, "w", encoding="utf-8") as f:
        f.write(md_content)

    return summary_file


@click.command(name="search")
@click.option("--topic", "-t", help="搜索主题（如mpc）")
@click.option("--query", "-q", help="自定义搜索查询")
@click.option("--id", "paper_id", help="搜索指定arXiv ID")
@click.option("--max-results", "-m", type=int, default=100, help="最大结果数")
@click.option("--last-7-days", "-7", is_flag=True, help="搜索过去7天")
@click.option("--output", "-o", help="输出目录")
@click.option("--send", help="发送到指定平台（如feishu）")
@click.option("--no-update", is_flag=True, help="不更新上次运行时间")
def search_cmd(topic, query, paper_id, max_results, last_7_days, output, send, no_update):
    """搜索arXiv论文

    \b
    示例:
      prcli search --topic mpc --last-7-days
      prcli search --query "secure multi-party computation" --max-results 50
      prcli search --id 2301.01234
      prcli search --topic mpc --send feishu
    """
    config = get_config()

    # 获取时间范围
    start_date, end_date, is_first = get_time_range(config, last_7_days)
    click.echo(f"搜索时间范围: {start_date.strftime('%Y-%m-%d')} 至 {end_date.strftime('%Y-%m-%d')}")

    # 搜索论文
    click.echo("正在搜索arXiv论文...")
    papers = search_papers(
        config,
        query=query,
        topic=topic,
        paper_id=paper_id,
        max_results=max_results,
        start_date=start_date if not paper_id else None,
        end_date=end_date if not paper_id else None
    )
    click.echo(f"找到 {len(papers)} 篇相关论文")

    # 输出目录
    if not output:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        output = Path(config["arxiv"]["paper_dir"]) / timestamp
    else:
        output = Path(output)

    # 生成总结
    if papers:
        click.echo("正在生成总结文档...")
        summary_file = generate_summary(papers, output, start_date, end_date, is_first)
        click.echo(f"总结已保存到: {summary_file}")

    # 更新上次运行时间
    if not no_update and not paper_id:
        update_last_run(config)
        click.echo(f"已更新上次运行时间")

    # 发送到飞书
    if send and send.lower() == "feishu":
        click.echo("发送到飞书功能开发中...")
        # TODO: 集成飞书发送

    click.echo("\n✅ 完成！")
    click.echo(f"结果保存在: {output}")
