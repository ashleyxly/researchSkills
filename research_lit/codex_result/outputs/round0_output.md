# Round 0: Task and Parameter Parsing

## Parsed Topic

本次主题为 **privacy-preserving inference for large language models under cloud-edge collaboration**。核心问题不是一般性的 LLM 隐私综述，而是关注在云端大模型与边缘/本地小模型或本地处理模块协作推理时，如何保护用户输入、上下文、隐私实体、提示词语义和推理中间表示，同时保持输出质量、低延迟和可部署性。

该主题横跨四个方向：AI/ML 中的 LLM 推理与小模型协同，NLP 中的 prompt/text privacy，Security/Privacy 中的 DP、MPC、HE、secure inference，Systems 中的 cloud-edge partitioning、routing、latency、bandwidth 和 energy trade-off。

## Parsed Sources

- web
- arXiv
- Semantic Scholar
- Google Scholar

实际执行时优先使用可追踪的公开论文页：arXiv、ACL Anthology、OpenReview、conference proceedings、NDSS/USENIX/IEEE/ACM 页面。Google Scholar 只作为发现入口，不作为最终可追踪证据源。

## Parsed Year Range

- 年份范围：2021-2026。
- 严格筛选该范围内论文。
- 允许 foundational works 进入背景讨论，但本次核心候选池优先限制在 2021-2026。

## Parsed CCF Scope

- 用户要求：CCF A, B。
- 处理规则：优先检索用户指定的顶会/期刊。
- 如果某个 venue 的 CCF 等级没有在本轮可查证来源中直接确认，标注 `needs verification`，不凭记忆断言。

## Parsed Field Scope

- AI
- NLP
- Security
- Systems

## Parsed Venue Scope

### AI / ML

- NeurIPS
- ICML
- ICLR

### NLP

- ACL
- EMNLP

### Security / Privacy

- CCS
- USENIX Security
- NDSS
- IEEE S&P

### Systems

- OSDI
- SOSP
- NSDI
- EuroSys

### Other

- 主题相关但非用户显式列出的 venue 可作为补充来源，例如 AAAI、ISCA、IEEE TPDS、IEEE TDSC、IEEE IoT Journal、Findings of ACL/EMNLP、IACR ePrint、PVLDB。
- 这些来源进入候选池时必须明确标注 venue/status 和 CCF status。

## Include Preprints

包含 preprints。arXiv 论文可以进入候选池，但不能与 peer-reviewed paper 混淆。如果发现正式会议/期刊版本，优先记录正式版本并保留 arXiv 链接。

## Candidate Limit

候选论文上限：40。

## Core Paper Limit

核心论文上限：15。

## Interpretation of the Task

本次调研真正关注的问题是：在用户不愿意把原始 prompt、敏感实体、私有上下文或全部推理状态暴露给云端 LLM 的前提下，是否可以通过边缘端处理、云端协作、隐私感知路由、语义草图、文本扰动、差分隐私、加密推理或模型切分来实现可用的 LLM inference。

因此，direct competitor 不只是 cryptographic private inference，也包括 prompt sanitization、token-level DP、local embedding perturbation、cloud-edge LLM/SLM collaboration、federated specialization 和 adaptive privacy-aware routing。后续 novelty risk 的重点是：已有工作是否已经覆盖了“敏感度感知 + 云边协作 + LLM inference + privacy-utility-latency trade-off”的组合。

## Context Boundary Declaration

- 本次调研只基于当前 `/research-lit` 命令。
- 不使用其他对话中的记忆、用户历史研究方向或以前的论文讨论。
- 不假设用户已有特定方法、实验设置、baseline 或研究结论。
- 如果后续需要引入额外背景，必须来自当前对话中的用户补充或联网搜索结果。
- 当前 Research Search State 是后续所有 Round 的唯一内部状态来源。

## Default Assumptions

- 如果论文有 arXiv 和正式发表版本，优先记录正式发表版本。
- 如果 CCF 等级不确定，标注 `needs verification`。
- 如果只读取到摘要或论文页面，标注 `abstract-level only` 或 `paper-page-level only`。
- preprint 可以进入候选池，但不能与 peer-reviewed paper 混淆。
- 不使用 Zotero、Obsidian、本地 PDF 或本地文件夹扫描。
- direct competitor 不单独作为一个 Round，但会贯穿在搜索、排序、分析和质量检查中。

## Research Search State Update

- Current Round: Round 0
- Completed: task parsing, source/year/field/venue/scope parsing
- Next Round: Round 1 Search Strategy Planning
- Candidate Papers So Far: 0
- Core Papers Selected: 0
- Possible Direct Competitors Found: 0
- Verification Issues: CCF status must be verified or marked needs verification
- Waiting for User Confirmation: skipped by explicit user instruction to execute all rounds
