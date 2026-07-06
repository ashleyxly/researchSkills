"""
飞书集成模块
"""
import os
import subprocess
import json
from pathlib import Path
from typing import Optional, Dict, Any
import click


def check_lark_cli() -> bool:
    """检查 lark-cli 是否可用"""
    try:
        result = subprocess.run(
            ["lark-cli", "--version"],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.returncode == 0
    except Exception:
        return False


def send_to_feishu(content: str, chat_id: Optional[str] = None) -> Dict[str, Any]:
    """发送消息到飞书"""
    config = get_config()
    target_chat = chat_id or config.get("feishu", {}).get("default_chat", "home")
    
    try:
        # 使用 lark-cli 发送消息
        result = subprocess.run(
            ["lark-cli", "im", "message", "send", "--chat", target_chat, "--text", content],
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            return {"success": True, "output": result.stdout}
        else:
            return {"success": False, "error": result.stderr}
    except Exception as e:
        return {"success": False, "error": str(e)}


def create_feishu_doc(title: str, content: str, folder: Optional[str] = None) -> Dict[str, Any]:
    """创建飞书文档"""
    try:
        # 先创建临时 markdown 文件
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False, encoding='utf-8') as f:
            temp_path = f.name
            f.write(content)
        
        # 使用 lark-cli 创建文档
        cmd = ["lark-cli", "docs", "create", "--title", title, temp_path]
        if folder:
            cmd.extend(["--folder", folder])
        
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        
        # 清理临时文件
        os.unlink(temp_path)
        
        if result.returncode == 0:
            return {"success": True, "output": result.stdout}
        else:
            return {"success": False, "error": result.stderr}
    except Exception as e:
        return {"success": False, "error": str(e)}


def upload_to_feishu(file_path: Path, folder: Optional[str] = None) -> Dict[str, Any]:
    """上传文件到飞书云空间"""
    try:
        cmd = ["lark-cli", "drive", "upload", str(file_path)]
        if folder:
            cmd.extend(["--folder", folder])
        
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            return {"success": True, "output": result.stdout}
        else:
            return {"success": False, "error": result.stderr}
    except Exception as e:
        return {"success": False, "error": str(e)}


from prcli.utils import get_config, ensure_dir
