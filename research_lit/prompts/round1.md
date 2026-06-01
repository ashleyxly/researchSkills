请继续执行 Round 1：制定联网搜索策略。

请基于 Round 0 的 Research Search State，制定详细的联网搜索计划。本轮不要开始搜索。

请输出：

# Round 1: Search Strategy Planning

## 1. Search Goals

说明本次搜索要覆盖哪些类型的论文：

- foundational papers
- recent papers
- direct competitors
- survey papers
- benchmark / dataset papers
- system papers
- privacy / security papers
- application papers

## 2. Field Decomposition

把研究主题拆成 4-8 个子方向。

每个子方向包括：

- 子方向名称
- 为什么需要检索
- 推荐关键词
- 可能相关会议/期刊
- 预期会找到什么类型的论文

## 3. Venue and CCF Strategy

根据用户指定的 fields、venues、ccf，列出优先检索的会议/期刊。

要求：

- 按领域组织，例如 AI / NLP / Security / Systems / Web / Database。
- 对每个会议/期刊标注：
  - field
  - likely CCF rank if known
  - whether rank needs verification
  - why it is relevant
- 不确定 CCF 等级时，不要猜，标注 needs verification。

## 4. Search Query Plan

生成 10-20 条具体 search queries。

每条 query 必须包含：

- Query
- Search target: arXiv / Semantic Scholar / Google Scholar / ACM DL / IEEE Xplore / USENIX / ACL Anthology / OpenReview / conference proceedings
- Purpose: survey / recent work / direct competitor / benchmark / method / system / theory
- Expected paper type
- Whether CCF filtering is needed

其中必须包含 4-6 条 competitor-oriented queries，用于查找可能威胁 novelty 的相邻工作。

competitor-oriented queries 可以围绕以下模式设计：

- [topic keyword] related work
- [method keyword] privacy preserving inference
- [topic keyword] cloud edge LLM
- [topic keyword] semantic sketch
- [topic keyword] local differential privacy
- [topic keyword] split inference
- [topic keyword] confidential inference
- [topic keyword] prompt sanitization
- [topic keyword] private LLM inference

注意：

Direct competitor search 不再单独作为一个 Round，因此本轮必须提前设计相关 query，Round 2 搜索时必须执行。

## 5. Venue-Targeted Search Plan

请列出下一轮需要重点检查的会议/期刊，并按领域组织：

### AI / ML

例如 NeurIPS、ICML、ICLR、AAAI、IJCAI、AISTATS、UAI。

### NLP

例如 ACL、EMNLP、NAACL、COLING、Findings of ACL、Findings of EMNLP。

### Security / Privacy

例如 IEEE S&P、USENIX Security、ACM CCS、NDSS、PETS、RAID、ACSAC。

### Systems / Networking

例如 OSDI、SOSP、NSDI、EuroSys、USENIX ATC、Middleware、SIGCOMM。

### Web / Data / IR

例如 WWW / TheWebConf、KDD、SIGIR、WSDM、CIKM、VLDB、SIGMOD、ICDE。

要求：

- 不需要机械覆盖所有会议；
- 优先选择与当前 topic 最相关的 venue；
- 每个相关领域至少设计 2-4 个 venue-targeted queries；
- query 应包含 venue 名称、年份范围和研究主题关键词。

## 6. Inclusion Criteria

说明哪些论文会被纳入候选池。

## 7. Exclusion Criteria

说明哪些论文会被排除，例如：

- 与主题只是关键词相似但问题不同；
- 没有技术贡献；
- 非学术博客；
- 无法查证来源；
- 过旧且非基础论文；
- 只做一般隐私政策讨论，不涉及模型推理或系统实现。

## 8. Stop Criteria

请给出明确停止条件，例如：

- 最多执行 N 条搜索 query；
- 最多保留 max candidates 篇候选论文；
- 每个子方向至少保留 2-3 篇；
- possible direct competitors 至少保留 3-5 篇；
- 如果连续若干 query 没有新论文，则停止扩展搜索。

## Research Search State Update

- Current Round:
- Completed:
- Next Round:
- Candidate Papers So Far:
- Core Papers Selected:
- Possible Direct Competitors Found:
- Verification Issues:
- Waiting for User Confirmation:

本轮只输出搜索计划，不要开始搜索。当前 Round 完成后请停止，等待我确认是否进入 Round 2。
