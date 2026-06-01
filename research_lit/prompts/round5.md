请继续执行 Round 5：领域图谱综合。

请基于前面所有论文分析，生成领域图谱综合。不要逐篇重复论文列表，而是进行主题化综合。

请输出：

# Round 5: Research Landscape Synthesis

## 1. Main Research Themes

按主题分组，而不是按论文逐篇罗列。

每个 theme 包括：

- theme name
- representative papers
- common problem setting
- common method pattern
- what has been solved
- what remains unsolved
- relation to our research topic

## 2. Timeline

按照年份说明这个方向的发展脉络：

- early / foundational works
- recent trend
- current frontier

## 3. Venue Distribution

说明相关论文主要出现在哪些会议/期刊：

- AI / ML
- NLP
- Security / Privacy
- Systems
- Web / Data / IR
- Other

## 4. CCF Distribution

在可查证的前提下，统计：

- CCF-A papers
- CCF-B papers
- CCF-C papers
- non-CCF / preprints
- unknown / needs verification

不要为了统计而猜 CCF 等级。

## 5. Consensus

总结领域内已经形成共识的观点。

例如：

- 哪些 threat model 被普遍采用；
- 哪些 privacy metrics 常见；
- 哪些 evaluation protocols 常见；
- 哪些方法已经被证明有效；
- 哪些假设比较脆弱。

## 6. Disagreements

总结领域内仍有分歧的问题，例如：

- privacy metric
- utility metric
- threat model
- local vs cloud capability
- whether cloud assistance is necessary
- evaluation protocol
- edge-side cost
- cloud-side benefit
- semantic abstraction 是否足够

## 7. Direct Competitor Analysis

总结哪些论文最可能成为 direct competitors，以及它们会怎样攻击我们的 novelty。

对每个 direct competitor 说明：

- 它覆盖了什么；
- 它没有覆盖什么；
- 它对我们的研究方向构成什么威胁；
- 我们必须如何区分。

## 8. Methodological Gaps

总结方法层面的 gap。

每个 gap 说明：

- existing works 的不足；
- 为什么不是简单工程优化；
- 是否可能形成新方法贡献。

## 9. Evaluation Gaps

总结实验与评价层面的 gap。

每个 gap 说明：

- 现有实验是否足以证明 cloud-edge collaboration 的必要性；
- 是否缺少强 baseline；
- 是否缺少 privacy-utility trade-off 分析；
- 是否缺少 cost / latency / energy 评价；
- 是否缺少 realistic threat model。

## 10. Opportunity Space

给出 5-8 个可以进入下一阶段 idea generation 的研究机会。

每个 opportunity 包括：

- name
- motivation
- related papers
- what remains unsolved
- possible technical direction
- required experiments
- risk level
- expected contribution

## Research Search State Update

- Current Round:
- Completed:
- Next Round:
- Candidate Papers So Far:
- Core Papers Selected:
- Possible Direct Competitors Found:
- Verification Issues:
- Waiting for User Confirmation:

本轮不要生成最终 Markdown 文件，下一轮再整理成 RESEARCH_LIT.md。当前 Round 完成后请停止，等待我确认是否进入 Round 6。
