请执行 Round 0：解析任务与参数。

命令如下：

/research-lit "privacy-preserving inference for large language models under cloud-edge collaboration"
— sources: web, arxiv, semantic-scholar, google-scholar
— years: 2021-2026
— ccf: A,B
— fields: AI,NLP,Security,Systems
— venues: NeurIPS, ICML, ICLR, ACL, EMNLP, CCS, USENIX Security, NDSS, IEEE S&P, OSDI, SOSP, NSDI, EuroSys
— include preprints: true
— max candidates: 40
— max core papers: 15

本轮只解析参数，不要联网搜索。

请输出：

# Round 0: Task and Parameter Parsing

## Parsed Topic

解析研究主题，并说明其核心含义。

## Parsed Sources

列出本次允许使用的信息源。

## Parsed Year Range

说明年份范围。

## Parsed CCF Scope

说明 CCF 过滤范围。

## Parsed Field Scope

说明领域范围。

## Parsed Venue Scope

按领域组织用户指定的会议/期刊：

### AI / ML

### NLP

### Security / Privacy

### Systems

### Other

## Include Preprints

说明是否包含预印本。

## Candidate Limit

说明候选论文数量上限。

## Core Paper Limit

说明核心论文数量上限。

## Interpretation of the Task

用 1-2 段解释本次调研真正关注的问题。

## Context Boundary Declaration

请明确声明：

- 本次调研只基于当前 /research-lit 命令；
- 不使用其他对话中的记忆、用户历史研究方向或以前的论文讨论；
- 不假设用户已有特定方法、实验设置、baseline 或研究结论；
- 如果后续需要引入额外背景，必须来自当前对话中的用户补充或联网搜索结果；
- 当前 Research Search State 是后续所有 Round 的唯一内部状态来源。

## Default Assumptions

列出默认假设，例如：

- 如果论文有 arXiv 和正式发表版本，优先记录正式发表版本；
- 如果 CCF 等级不确定，标注 needs verification；
- 如果只读取到摘要或论文页面，标注 abstract-level only 或 paper-page-level only；
- preprint 可以进入候选池，但不能与 peer-reviewed paper 混淆；
- 不使用 Zotero、Obsidian、本地 PDF 或本地文件夹扫描；
- direct competitor 不单独作为一个 Round，但会贯穿在搜索、排序、分析和质量检查中。

## Research Search State Update

- Current Round:
- Completed:
- Next Round:
- Candidate Papers So Far:
- Core Papers Selected:
- Possible Direct Competitors Found:
- Verification Issues:
- Waiting for User Confirmation:

当前 Round 完成后请停止，等待我确认是否进入 Round 1。
