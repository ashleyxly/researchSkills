请继续执行 Round 7：文献综述质量检查。

请审查刚刚生成的 RESEARCH_LIT.md，并在质量检查后，直接输出修订后的最终版本 RESEARCH_LIT.md。

本轮目标不是生成单独的 quality check 文件，而是：

1. 检查 RESEARCH_LIT.md 是否存在问题；
2. 明确指出需要修复的地方；
3. 根据检查结果，直接修订 RESEARCH_LIT.md；
4. 最后输出一个可直接保存的最终版 RESEARCH_LIT.md。

请从以下角度检查：

1. 是否覆盖了用户指定的 years？
2. 是否覆盖了用户指定的 fields？
3. 是否优先检查了用户指定的 venues？
4. 是否标注了 CCF status？
5. 是否把不确定 CCF 标成 needs verification？
6. 是否区分了 peer-reviewed paper 和 preprint？
7. 是否有明显遗漏的 direct competitors？
8. 是否有论文只是关键词相似但实际不相关？
9. 是否有编造 citation、venue 或实验结果的风险？
10. Open Gaps 是否足够具体，能否直接进入 idea generation？
11. 是否有过度依赖 arXiv 而忽略会议/期刊论文的问题？
12. 是否需要补充某个特定领域，例如 Security / Systems / NLP？
13. 是否有某些核心论文只停留在 abstract-level，需要后续 PDF-level reading？
14. 是否有某些 direct competitor 的 novelty risk 被低估？
15. 是否需要补充 survey、benchmark 或 evaluation protocol 相关论文？

请输出：

# Round 7: Literature Review Quality Check

## 1. Quality Check Summary

总体评价这份文献综述是否可以进入下一阶段 idea generation。

## 2. Missing Coverage

列出可能遗漏的方向、会议、期刊或关键词。

## 3. Suspicious or Weak Entries

列出可能不够相关、证据级别过低或需要删除的论文。

## 4. CCF Verification Needed

列出所有 CCF status 仍然需要核验的会议/期刊/论文。

## 5. Papers That Need PDF-Level Reading

列出需要进一步读 PDF 的论文，并说明为什么。

## 6. Direct Competitor Risk Recheck

重新检查 direct competitors，判断是否有 novelty risk 被低估。

## 7. Gap Quality Check

逐条检查 open gaps 是否满足：

- 具体；
- 可实验验证；
- 与现有工作有明确区别；
- 有潜在贡献；
- 不只是工程优化；
- 不只是已有论文换场景。

## 8. Recommended Fixes Before Moving to Idea Generation

列出进入下一阶段前必须修复的问题。

## 9. Final Decision

请给出以下判断之一：

- Ready for idea generation
- Needs minor fixes before idea generation
- Needs additional literature search
- Not ready

并说明原因。

## Research Search State Update

- Current Round:
- Completed:
- Next Round:
- Candidate Papers So Far:
- Core Papers Selected:
- Possible Direct Competitors Found:
- Verification Issues:
- Waiting for User Confirmation:

当前 Round 已完成。整个论文调研流程结束。
