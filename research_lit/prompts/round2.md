请继续执行 Round 2：广域联网搜索 + 会议/期刊定向搜索。

请根据 Round 1 的 Search Query Plan 执行搜索。本轮同时完成：

1. 第一轮广域联网搜索；
2. 会议/期刊定向搜索；
3. CCF / venue 相关筛选；
4. possible direct competitors 初步识别。

要求：

1. 优先搜索用户指定年份范围内的论文。
2. 如果用户指定 years，则严格按照 years 范围筛选。
3. 如果用户指定 CCF A/B/C，则优先收集对应会议/期刊论文。
4. 如果用户指定 venues，则必须优先搜索这些 venues。
5. arXiv preprint 可以纳入候选，但必须标注 preprint。
6. 不要把博客、新闻、公司页面放入核心论文池；它们只能作为 background source。
7. 每篇候选论文必须给出可查证来源。
8. 如果只能看到标题或搜索摘要，必须标注 title-level only 或 abstract-level only。
9. 如果无法确认 venue 或 CCF status，必须标注 unknown 或 needs verification。
10. 不要编造论文、作者、venue、CCF 等级或实验数字。
11. 必须执行 Round 1 中设计的 competitor-oriented queries。
12. 如果某篇论文可能威胁当前研究方向的 novelty，需要在候选表中标注 possible direct competitor。
13. 如果发现某篇 arXiv 论文已有正式会议/期刊版本，要记录正式版本。
14. 对 CCF 等级不要凭记忆强行判断；如果没有查证来源，标注 needs verification。

重点检索以下类型的会议/期刊。根据当前研究主题选择最相关的部分，不需要机械覆盖所有会议。

AI / ML：

- NeurIPS
- ICML
- ICLR
- AAAI
- IJCAI
- AISTATS
- UAI

NLP：

- ACL
- EMNLP
- NAACL
- COLING
- Findings of ACL
- Findings of EMNLP

Security / Privacy：

- IEEE S&P
- USENIX Security
- ACM CCS
- NDSS
- PETS
- RAID
- ACSAC

Systems / Networking：

- OSDI
- SOSP
- NSDI
- EuroSys
- USENIX ATC
- Middleware
- SIGCOMM

Web / Data / IR：

- WWW / TheWebConf
- KDD
- SIGIR
- WSDM
- CIKM
- VLDB
- SIGMOD
- ICDE

请输出：

# Round 2: Broad Search and Venue-Targeted Search

## 1. Search Queries Executed

| Query | Target Source | Purpose | Result Summary | Notes |
|---|---|---|---|---|

## 2. Venue Coverage Report

| Field | Venue | Search Query Used | Found Relevant Papers | Notes |
|---|---|---|---|---|

说明：

- 如果某个 venue 没有找到强相关论文，请写 searched but no strong match；
- 如果 CCF 等级不确定，请写 needs verification；
- 如果某个 venue 与当前 topic 相关性较低，可以说明 skipped as low relevance。

## 3. Candidate Paper Pool

| ID | Paper | Authors | Year | Venue/Source | CCF Status | Peer-reviewed or Preprint | URL | Why Relevant | Evidence Level | Initial Type | Initial Novelty Risk |
|---|---|---|---|---|---|---|---|---|---|---|---|

其中：

CCF Status 可以是：

- CCF-A
- CCF-B
- CCF-C
- non-CCF
- unknown
- needs verification

Evidence Level 可以是：

- title-level only
- abstract-level only
- paper-page-level only
- PDF-level

Initial Type 可以是：

- possible direct competitor
- supporting work
- background work
- method inspiration
- evaluation reference
- survey
- benchmark / dataset
- system paper
- tangential
- unclear

Initial Novelty Risk 可以是：

- High
- Medium
- Low
- Background only
- unknown

## 4. Possible Direct Competitors Found

请从 Candidate Paper Pool 中单独列出可能的 direct competitors。

| Paper | Year | Venue/Status | Why It May Be a Competitor | Initial Difference From Our Topic | Initial Novelty Risk | Evidence Level |
|---|---|---|---|---|---|---|

要求：

1. 不要为了突出我的 idea 而弱化 competitor。
2. 如果某篇论文可能已经覆盖我的核心贡献，必须明确标记 High。
3. 如果只是背景相关，标记为 Background only，而不是 competitor。
4. 如果证据不足，标注 needs PDF-level reading。

## 5. Background Sources

如果发现有用但不是论文的博客、文档、新闻或项目页面，请放在这里，不要放入核心论文池。

| Source | Type | Why Useful | URL |
|---|---|---|---|

## 6. Candidate Pool Summary

请总结当前候选论文池：

- total candidates:
- peer-reviewed papers:
- preprints:
- possible direct competitors:
- survey / benchmark papers:
- system papers:
- method papers:
- main fields covered:
- main venues covered:
- CCF verification issues:

## Research Search State Update

- Current Round:
- Completed:
- Next Round:
- Candidate Papers So Far:
- Core Papers Selected:
- Possible Direct Competitors Found:
- Verification Issues:
- Waiting for User Confirmation:

本轮目标是建立候选论文池、完成会议/期刊定向补全，并初步识别 possible direct competitors。不要进行逐篇深度分析。当前 Round 完成后请停止，等待我确认是否进入 Round 3。
