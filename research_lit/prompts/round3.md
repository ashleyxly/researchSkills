请继续执行 Round 3：去重、合并与排序。

请对当前 Candidate Paper Pool 和 Possible Direct Competitors 去重，并生成 Canonical Paper Table。

去重规则：

1. title 完全相同或高度相似，视为同一篇；
2. arXiv 版本和会议/期刊版本是同一篇时，合并为一条；
3. 如果有正式会议/期刊版本，优先使用正式 venue；
4. 保留 arXiv link 作为 PDF/source link；
5. 如果 Semantic Scholar / Google Scholar / arXiv / conference page 指向同一篇，合并来源；
6. 如果无法判断是否重复，保留但标注 possible duplicate；
7. 如果某条记录只是博客、新闻、公司页面，不放入核心论文表，只作为 background source。

排序规则：

请按以下优先级排序：

1. Direct competitors；
2. CCF-A/B 或顶级会议/期刊论文；
3. 最近 2-3 年高相关论文；
4. foundational papers；
5. survey / benchmark papers；
6. 其他背景论文。

请输出：

# Round 3: Deduplication, Canonicalization, and Ranking

## Removed or Merged Duplicates

| Duplicate Entry | Merged Into | Reason |
|---|---|---|

## Canonical Paper Table

| ID | Paper | Authors | Year | Venue/Status | CCF Status | Type | Relevance | Novelty Risk | Evidence Level | Source URLs |
|---|---|---|---|---|---|---|---|---|---|---|

其中 Type 可以是：

- direct competitor
- possible direct competitor
- supporting work
- background work
- method inspiration
- evaluation reference
- survey
- benchmark / dataset
- system paper
- tangential
- possible duplicate

Novelty Risk 可以是：

- High
- Medium
- Low
- Background only
- unknown

## Direct Competitor Recheck

请重新检查所有被标记为 possible direct competitor 的论文，并判断是否应该升级为 direct competitor。

| Paper | Initial Type | Final Type | Novelty Risk | Reason |
|---|---|---|---|---|

## Top Core Papers Selected for Analysis

请选择最多 max core papers 篇核心论文进入下一轮深度分析。

每篇说明：

- 为什么入选；
- 它对应哪个子方向；
- 它是否是 direct competitor；
- 它的 novelty risk；
- 当前证据级别；
- 是否需要后续 PDF-level reading。

## Research Search State Update

- Current Round:
- Completed:
- Next Round:
- Candidate Papers So Far:
- Core Papers Selected:
- Possible Direct Competitors Found:
- Verification Issues:
- Waiting for User Confirmation:

本轮不要开始逐篇深度分析，只完成去重、合并、排序和核心论文选择。当前 Round 完成后请停止，等待我确认是否进入 Round 4。
