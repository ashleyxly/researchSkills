# research_lit/prompts 使用说明

本目录提供一套用于“多轮论文调研”的 prompt 模板。它不是一次性生成综述的提示词，而是把文献调研拆成 8 个可追踪的 Round，逐步完成从研究主题解析、搜索策略制定、联网检索、去重排序、核心论文分析、领域图谱综合，到最终 `RESEARCH_LIT.md` 生成与质量检查的完整流程。

适用场景包括：

- 为一个新的研究方向快速建立文献池；
- 做 idea generation 前的 related work 梳理；
- 检查一个研究想法是否已有 direct competitors；
- 生成可继续扩展的 `RESEARCH_LIT.md`；
- 为 novelty check、experiment planning、research refinement 准备输入材料。

---

## 1. 文件说明

当前目录建议包含以下文件：

```text
research_lit/prompts/
├── _system_prompt.md
├── round0.md
├── round1.md
├── round2.md
├── round3.md
├── round4.md
├── round5.md
├── round6.md
└── round7.md
```

各文件作用如下：

| 文件 | 作用 |
|---|---|
| `_system_prompt.md` | 全局系统提示词。定义助手身份、能力边界、禁止事项、Round 顺序、状态维护方式、输出规范和质量要求。 |
| `round0.md` | 解析用户的 `/research-lit` 命令、研究主题和检索参数。本轮不联网搜索。 |
| `round1.md` | 制定联网搜索策略，包括子方向拆解、venue 策略、query plan、纳入/排除标准和停止条件。本轮不搜索。 |
| `round2.md` | 执行广域搜索和会议/期刊定向搜索，建立 Candidate Paper Pool，并初步识别 possible direct competitors。 |
| `round3.md` | 对候选论文去重、合并、排序，生成 Canonical Paper Table，并选择 Top Core Papers。 |
| `round4.md` | 对核心论文逐篇进行结构化分析，包括问题、方法、结果、相关性、novelty risk、difference、limitation 和 gap。 |
| `round5.md` | 综合领域图谱，归纳 themes、timeline、venue distribution、consensus、disagreements、methodological gaps、evaluation gaps 和 opportunity space。 |
| `round6.md` | 生成完整的 `RESEARCH_LIT.md` 文献综述草稿。 |
| `round7.md` | 对 `RESEARCH_LIT.md` 做质量检查，并输出修订后的最终版。 |

---

## 2. 核心使用原则

使用这组 prompts 时，请遵守以下原则：

1. **一个研究主题对应一个完整会话或一个独立任务目录。**  
   不建议在同一个窗口中混合多个研究主题，否则 Research Search State 容易混乱。

2. **不要一次性粘贴 round0 到 round7。**  
   这套流程的设计目标是“逐轮推进”。每轮结束后，模型需要等待用户确认，再进入下一轮。

3. **必须先使用 `_system_prompt.md`。**  
   它定义了整个流程的行为边界。如果不先提供全局提示词，后续 round prompt 的约束可能不稳定。

4. **Round 0 的示例 topic 需要替换。**  
   `round0.md` 中自带的 `/research-lit "privacy-preserving inference for large language models under cloud-edge collaboration"` 只是示例。正式使用时应替换成自己的研究主题和检索参数。

5. **联网检索阶段必须保留不确定性标注。**  
   如果只看到标题、摘要或论文页面，不能伪装成已读全文。需要标注 `title-level only`、`abstract-level only`、`paper-page-level only` 或 `needs PDF-level reading`。

6. **不要编造 citation、venue、CCF 等级、实验数字或 BibTeX。**  
   如果 CCF 等级不确定，写 `needs verification`。如果论文只有 arXiv 版本，要明确标注为 preprint。

7. **Direct competitors 要严格处理。**  
   如果某篇论文可能覆盖当前研究想法的核心贡献，必须标记为 High Novelty Risk，而不是为了突出自己的 idea 而弱化风险。

---

## 3. 在 ChatGPT 网页窗口中使用

### 3.1 推荐方式：新开一个干净窗口

建议为每个研究主题新开一个 ChatGPT 对话窗口。这样可以减少其他历史上下文对文献调研的影响。

### 3.2 第一步：粘贴全局提示词

在新窗口中，先粘贴 `_system_prompt.md` 的全部内容。

如果当前界面支持“系统提示词 / 自定义 GPT / Project Instructions”，可以把 `_system_prompt.md` 放到系统级 instruction 中。

如果只是普通 ChatGPT 网页窗口，可以直接发送：

```text
下面是本轮对话的全局任务说明。请把它作为后续任务的最高优先级工作规范。
[粘贴 _system_prompt.md 全文]
```

### 3.3 第二步：准备 Round 0 命令

打开 `round0.md`，把其中的示例命令替换成自己的研究主题。

模板如下：

```text
/research-lit "<your research topic>"
— sources: web, arxiv, semantic-scholar, google-scholar
— years: 2021-2026
— ccf: A,B
— fields: AI,NLP,Security,Systems
— venues: NeurIPS, ICML, ICLR, ACL, EMNLP, CCS, USENIX Security, NDSS, IEEE S&P, OSDI, SOSP, NSDI, EuroSys
— include preprints: true
— max candidates: 40
— max core papers: 15
```

可以根据任务修改：

- `years`：年份范围；
- `ccf`：CCF 过滤范围；
- `fields`：研究领域；
- `venues`：优先搜索的会议/期刊；
- `include preprints`：是否允许 arXiv 等预印本；
- `max candidates`：候选论文池上限；
- `max core papers`：核心论文深读上限。

### 3.4 第三步：按 Round 顺序推进

推荐执行顺序：

```text
1. 发送 round0.md
2. 检查 Round 0 输出是否正确
3. 确认后发送 round1.md
4. 检查搜索策略
5. 确认后发送 round2.md
6. 检查候选论文池
7. 确认后发送 round3.md
8. 检查去重和核心论文选择
9. 确认后发送 round4.md
10. 检查核心论文分析
11. 确认后发送 round5.md
12. 检查领域图谱和 gap
13. 确认后发送 round6.md
14. 得到 RESEARCH_LIT.md 草稿
15. 确认后发送 round7.md
16. 得到最终版 RESEARCH_LIT.md
```

每轮结束后，如果结果明显有问题，应先要求模型修改当前 Round，而不是直接进入下一轮。例如：

```text
Round 2 中 Security / Privacy 方向覆盖不足，请补充 CCS、USENIX Security、NDSS、IEEE S&P 中 2021-2026 年相关论文，然后重新输出本轮结果。
```

或者：

```text
Round 3 中 direct competitor 风险判断过弱，请重新检查 Novelty Risk，并把可能覆盖核心贡献的论文标为 High。
```

### 3.5 ChatGPT 使用注意事项

在 ChatGPT 中使用时，建议注意：

- Round 2 需要联网搜索，请确保当前模型支持浏览网页；
- 如果搜索结果太长，可以要求模型分批输出；
- 如果某些论文需要 PDF-level reading，可以在后续单独上传 PDF；
- 如果模型开始跳轮次，应提醒它“只执行当前 Round”；
- 如果模型遗漏 Research Search State，应要求它补全；
- 不建议在 Round 2 之后换窗口，因为后续 Round 依赖前面维护的 Research Search State。

---

## 4. 在 Codex 中使用

Codex 更适合处理文件、仓库结构、批量整理和生成 Markdown 文件。如果目标是把调研结果沉淀成仓库文件，推荐使用 Codex。

### 4.1 推荐目录结构

可以在项目中使用如下结构：

```text
your_project/
├── research_lit/
│   ├── prompts/
│   │   ├── _system_prompt.md
│   │   ├── round0.md
│   │   ├── round1.md
│   │   ├── round2.md
│   │   ├── round3.md
│   │   ├── round4.md
│   │   ├── round5.md
│   │   ├── round6.md
│   │   └── round7.md
│   └── outputs/
│       └── your_topic/
│           ├── ROUND0.md
│           ├── ROUND1.md
│           ├── ROUND2.md
│           ├── ROUND3.md
│           ├── ROUND4.md
│           ├── ROUND5.md
│           ├── RESEARCH_LIT_DRAFT.md
│           └── RESEARCH_LIT.md
└── README.md
```

### 4.2 给 Codex 的启动提示词

在 Codex 工作区中，可以先发送：

```text
请阅读 research_lit/prompts/_system_prompt.md 和 research_lit/prompts/round0.md 到 round7.md。

这些文件是一个多轮论文调研流程的 prompt 模板，不是要执行的代码。请先理解它们的结构和用途，然后告诉我：

1. 每个文件的作用；
2. 使用这套 prompts 完成一次文献调研的推荐流程；
3. 哪些地方需要我替换成自己的 research topic 和参数；
4. 如果要把每轮输出保存到 research_lit/outputs/<topic>/，你建议如何组织文件。

不要现在执行文献搜索，也不要自动进入 Round 0。
```

### 4.3 让 Codex 执行 Round 0

确认 Codex 已理解后，再发送：

```text
现在请根据 research_lit/prompts/_system_prompt.md 和 research_lit/prompts/round0.md 执行 Round 0。

请把 round0.md 中的示例主题替换为下面的主题和参数：

/research-lit "<your research topic>"
— sources: web, arxiv, semantic-scholar, google-scholar
— years: 2021-2026
— ccf: A,B
— fields: AI,NLP,Security,Systems
— venues: NeurIPS, ICML, ICLR, ACL, EMNLP, CCS, USENIX Security, NDSS, IEEE S&P, OSDI, SOSP, NSDI, EuroSys
— include preprints: true
— max candidates: 40
— max core papers: 15

只执行 Round 0，不要进入 Round 1。
请把输出保存为 research_lit/outputs/<topic>/ROUND0.md。
```

### 4.4 后续 Round 的 Codex 提示词模板

后续每轮可以使用类似模板：

```text
请基于已经保存的前一轮输出，以及 research_lit/prompts/_system_prompt.md 和 research_lit/prompts/roundN.md，执行 Round N。

要求：

1. 只执行当前 Round；
2. 不要跳到下一轮；
3. 保留 Research Search State Update；
4. 不确定的信息必须标注 unknown / needs verification / abstract-level only / needs PDF-level reading；
5. 如果需要联网搜索，请说明你将使用哪些 query，并保留来源链接；
6. 将本轮输出保存为 research_lit/outputs/<topic>/ROUNDN.md。
```

其中 `roundN.md` 和 `ROUNDN.md` 替换为当前轮次，例如 `round2.md`、`ROUND2.md`。

### 4.5 Codex 使用注意事项

使用 Codex 时需要注意：

- 如果 Codex 环境不能联网，Round 2 无法真正完成搜索。此时可以让 ChatGPT 网页窗口完成 Round 2，再把结果粘贴给 Codex 继续整理。
- Codex 适合生成、修改和保存 `RESEARCH_LIT.md`，但文献真实性仍然需要可查证来源。
- 如果让 Codex 写入文件，应明确输出路径，避免覆盖 prompts 模板。
- 建议把每轮输出单独保存，方便回溯错误来源。
- 不建议让 Codex 一次性执行全部 Round，否则容易跳过确认、弱化 direct competitor 检查，或者丢失中间状态。

---

## 5. 推荐工作流：ChatGPT + Codex 结合

如果希望兼顾联网搜索和文件管理，可以采用下面的混合流程：

1. **ChatGPT 网页窗口**
   - 负责 Round 0 到 Round 5；
   - 特别是 Round 2 的联网搜索、venue 检索、候选论文池建立；
   - 每轮结束后复制输出。

2. **Codex**
   - 把每轮输出保存到 `research_lit/outputs/<topic>/`；
   - 检查 Markdown 表格格式；
   - 在 Round 6 生成 `RESEARCH_LIT_DRAFT.md`；
   - 在 Round 7 后生成最终 `RESEARCH_LIT.md`；
   - 可以额外生成 `CITATION_TODO.md`、`GAPS.md`、`DIRECT_COMPETITORS.md` 等辅助文件。

推荐保存结构：

```text
research_lit/outputs/<topic>/
├── ROUND0_TASK_AND_PARAMETERS.md
├── ROUND1_SEARCH_STRATEGY.md
├── ROUND2_CANDIDATE_POOL.md
├── ROUND3_CANONICAL_TABLE.md
├── ROUND4_CORE_PAPER_ANALYSIS.md
├── ROUND5_LANDSCAPE_SYNTHESIS.md
├── RESEARCH_LIT_DRAFT.md
├── RESEARCH_LIT.md
├── DIRECT_COMPETITORS.md
├── GAPS.md
└── CITATION_TODO.md
```

---

## 6. 如何修改研究主题

`round0.md` 中的主题和参数是最需要用户修改的部分。

例如，原始示例可能是：

```text
/research-lit "privacy-preserving inference for large language models under cloud-edge collaboration"
```

如果你要调研 agent privacy benchmark，可以改成：

```text
/research-lit "privacy leakage detection and benchmark construction for LLM agents with tool use"
— sources: web, arxiv, semantic-scholar, google-scholar
— years: 2021-2026
— ccf: A,B
— fields: AI,NLP,Security,Systems
— venues: NeurIPS, ICML, ICLR, ACL, EMNLP, CCS, USENIX Security, NDSS, IEEE S&P, NDSS, WebConf
— include preprints: true
— max candidates: 50
— max core papers: 15
```

如果你要做更宽泛的 survey，可以放宽 CCF 和 venue 限制：

```text
/research-lit "privacy risks and defenses in autonomous LLM agents"
— sources: web, arxiv, semantic-scholar, google-scholar
— years: 2020-2026
— ccf: A,B,unknown
— fields: AI,NLP,Security,Systems,HCI
— venues: NeurIPS, ICML, ICLR, ACL, EMNLP, CCS, USENIX Security, NDSS, IEEE S&P, CHI, CSCW
— include preprints: true
— max candidates: 60
— max core papers: 20
```

---

## 7. 常见问题

### Q1: 可以直接把所有 prompts 一次性丢给模型吗？

不建议。  
这套 prompts 的关键是逐轮推进和状态维护。一次性粘贴可能导致模型跳过确认、漏掉中间表格、弱化 direct competitor 分析，或者在没有完成搜索的情况下直接生成综述。

### Q2: Round 2 搜索结果太多怎么办？

可以要求模型按领域分批输出，例如：

```text
请先只输出 Security / Privacy 和 Systems 方向的 Round 2 搜索结果，AI / NLP 方向下一条消息继续。
```

但需要确保最后仍然合并成完整 Candidate Paper Pool。

### Q3: 如果模型找不到 CCF 等级怎么办？

不要让模型猜。  
应标注 `needs verification`，并在 Round 7 的 `CCF Verification Needed` 中列出。

### Q4: 如果某篇论文只看到了摘要怎么办？

必须标注 `abstract-level only`。  
不能把摘要级别分析写成全文级别分析。

### Q5: 如果发现某篇论文很像自己的 idea 怎么办？

应在 Round 2 标记为 `possible direct competitor`，在 Round 3 重新检查是否升级为 `direct competitor`，在 Round 4 进行严格分析，并在 Round 7 重新检查 novelty risk 是否被低估。

### Q6: 最终产物是什么？

最终产物是 `RESEARCH_LIT.md`。  
它应该包括：

- search configuration；
- search queries used；
- venue coverage report；
- canonical literature table；
- core paper notes；
- research themes；
- consensus and disagreements；
- direct competitors；
- open gaps for idea generation；
- recommended deep reads；
- citation TODO；
- limitations of this search。

---

## 8. 最小使用示例

如果只是想快速跑一次完整流程，可以按下面做：

```text
Step 1:
新建 ChatGPT 对话，粘贴 _system_prompt.md。

Step 2:
复制 round0.md，替换 research topic 和参数，发送。

Step 3:
检查 Round 0 输出，确认无误后发送：
继续，请执行 Round 1。

或者直接粘贴 round1.md。

Step 4:
重复执行 round2.md 到 round7.md。

Step 5:
保存 Round 7 输出的最终版 RESEARCH_LIT.md。
```

---

## 9. 维护建议

后续可以考虑增加以下文件：

```text
research_lit/prompts/
├── README.md
├── examples/
│   ├── example_round0_agent_privacy.md
│   ├── example_round0_cloud_edge_llm.md
│   └── example_round0_vlm_safety.md
└── outputs/
    └── .gitkeep
```

也可以增加一个 `round0_template.md`，专门作为空白模板，避免用户每次手动删除示例 topic。

推荐模板：

```text
/research-lit "<YOUR_TOPIC>"
— sources: web, arxiv, semantic-scholar, google-scholar
— years: <START_YEAR>-<END_YEAR>
— ccf: A,B,unknown
— fields: <FIELD_1>,<FIELD_2>,<FIELD_3>
— venues: <VENUE_1>, <VENUE_2>, <VENUE_3>
— include preprints: true
— max candidates: 40
— max core papers: 15
```

---

## 10. 一句话总结

这组 prompts 的正确使用方式是：先用 `_system_prompt.md` 固定全局规则，再按 `round0.md` 到 `round7.md` 逐轮执行；ChatGPT 更适合联网检索和分析，Codex 更适合保存、整理和生成仓库文件；最终目标是得到一份可追踪、可复用、面向 idea generation 的 `RESEARCH_LIT.md`。
