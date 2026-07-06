# prcli - Paper CLI

学术论文搜索、阅读和写作工具包。

## 安装

```bash
cd prcli
pip install -e .
```

## 功能

### 1. 搜索模块 (search)

```bash
# 搜索 MPC 相关论文
prcli search --topic mpc --last-7-days

# 自定义关键词搜索
prcli search --query "secure multi-party computation" --max-results 50

# 搜索并自动发送到飞书
prcli search --topic mpc --send feishu

# 搜索指定 arXiv ID
prcli search --id 2605.03213
```

### 2. 阅读模块 (read)

```bash
# 从 PDF 创建阅读器
prcli read /path/to/paper.pdf --output ./reading/

# 从 arXiv ID 创建阅读器
prcli read --arxiv 2605.03213

# 创建中英文对照版
prcli read /path/to/paper.pdf --bilingual

# 只翻译摘要和引言
prcli read /path/to/paper.pdf --sections abstract,introduction

# 提取图片
prcli read /path/to/paper.pdf --extract-images

# 生成 HTML 预览
prcli read /path/to/paper.pdf --html
```

### 3. 引用模块 (cite)

```bash
# 从文本提取引用
prcli cite --text "如[1]所示..."

# 从文件提取并保存 BibTeX
prcli cite --file paper.md --output refs.bib
```

### 4. 写作模块 (write)

```bash
# 润色文本
prcli write --polish --text "我们做了实验..."

# 生成摘要模板
prcli write --abstract
```

### 5. 图表模块 (figure)

```bash
# 审计图表
prcli figure --audit --file paper.md
```

### 6. 飞书集成 (feishu)

```bash
# 发送消息
prcli feishu --send "消息内容"

# 创建文档
prcli feishu --create-doc --title "文档标题" --file paper.md
```

## 配置

配置文件位置：
- `./config.yaml`
- `~/.prcli/config.yaml`

示例配置：

```yaml
work_dir: /home/yutong_wu/tianyuan_nie

arxiv:
  default_query: "cat:cs.CR OR cat:cs.AI OR cat:cs.LG"
  paper_dir: /home/yutong_wu/tianyuan_nie/paper
  last_run_file: /home/yutong_wu/tianyuan_nie/paper/.last_run
  keywords:
    mpc:
      - "secure multi-party computation"
      - "multiparty computation"
      - "MPC"

feishu:
  enabled: true
  default_chat: "home"

reader:
  default_language: bilingual
  extract_figures: true
  extract_tables: true
```

## Nature Skills 集成

prcli 集成了 nature-skills 的功能：

- nature-reader: 论文阅读和翻译
- nature-academic-search: 学术搜索
- nature-citation: 引用管理
- nature-writing: 写作辅助
- nature-figure: 图表处理

## 环境

需要激活 conda 环境：

```bash
source ~/miniconda3/etc/profile.d/conda.sh
conda activate nty-agent
```
