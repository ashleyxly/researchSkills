import os
import yaml
from pathlib import Path


def get_config():
    """获取配置"""
    # 可能的配置文件位置
    config_paths = [
        Path("./config.yaml"),
        Path.home() / ".prcli" / "config.yaml",
        Path("/home/yutong_wu/tianyuan_nie/prcli/config.yaml"),
    ]

    for config_path in config_paths:
        if config_path.exists():
            with open(config_path, "r", encoding="utf-8") as f:
                return yaml.safe_load(f)

    # 默认配置
    return {
        "work_dir": "/home/yutong_wu/tianyuan_nie",
        "arxiv": {
            "default_query": "cat:cs.CR OR cat:cs.AI OR cat:cs.LG",
            "paper_dir": "/home/yutong_wu/tianyuan_nie/paper",
            "last_run_file": "/home/yutong_wu/tianyuan_nie/paper/.last_run",
        },
    }


def ensure_dir(path):
    """确保目录存在"""
    os.makedirs(path, exist_ok=True)
    return path
