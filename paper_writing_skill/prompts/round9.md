# Round 9: Appendix and Compression

请执行 Round 9：附录同步与篇幅压缩。先遵循同目录 [_system_prompt.md](_system_prompt.md) 的任务约定。

读取 `writing_state.json`、本轮所需的上游材料和作者最新要求，核对版本后进入本轮。

## 本轮输入

最新正文、附录、算法、图表、符号表与明确的篇幅目标。

## 推荐 Skill

nature-polishing。按当前写作问题选择相应 Skill。

## 本轮任务

1. 逐节说明附录支撑的正文主张，检查正文与附录之间的交叉引用。
2. 同步符号、参数、公式、算法和实验条件，合并重复定义并清理过时内容。
3. 围绕充分支持结论所需的证据压缩篇幅，保留必要证明、复现信息、负结果和重要条件。
4. 区分正文的核心证据与附录的扩展细节，按当前文章要求分配篇幅。
5. 交付完整替换内容和删改理由，为正文仍依赖的证明或实现说明补齐相应附录。

## 输出与保存

将本轮报告保存为 `ROUND9.md`，记录采用版本、主要发现、修改内容、检查结果和下一步。相关产出：

- 同步后的正文与附录
- appendix_map.md
- revision_log.csv

同步 `writing_state.json` 和 `revision_log.csv`。在对话中工作时，输出可直接保存的完整内容。

## 完成条件

正文与附录同版本，篇幅符合目标，关键证明和复现信息完整。

## Paper Writing State Update

- Current Round / Status：当前轮次与进展状态。
- Source of Truth：采用的稿件、代码和结果版本。
- Completed / Changed Files：本轮完成内容和修改文件。
- Evidence / Checks：证据出处、检查方式与结果。
- Open Issues / Affected Claims：待处理事项及影响的主张。
- Next Round / Next Action：下一轮或需要回查的上游工作。
- Execution Scope：当前工作范围及其完成情况。
