# Round 11: Finalization and Handoff

请执行 Round 11：一致性终检与定稿交付。先遵循同目录 [_system_prompt.md](_system_prompt.md) 的任务约定。

读取 `writing_state.json`、本轮所需的上游材料和作者最新要求，核对版本后进入本轮。

## 本轮输入

候选 PDF、生成该 PDF 的源码、图表、文献、证据索引、各轮修改与检查记录。

## 推荐 Skill

submission-audit、citation-verifier。按当前写作问题选择相应 Skill。

## 本轮任务

1. 从标题和摘要追溯至结果与附录，核对主张、数字、实验设置和适用范围，完成剩余修订。
2. 核对公式、算法、方法图和实现说明，确认图表引用准确、图注与图文件一致。
3. 整理同一版本的 PDF、源码、图表、文献和证据索引，用文件清单、哈希及编译记录标识定稿。
4. 依据作者记录完善核验信息和文章所需声明，汇总检查结果与处理情况。
5. 交付论文定稿及文件索引；将仍需处理的事项落实到具体材料和操作。

## 输出与保存

将本轮报告保存为 `ROUND11.md`，记录采用版本、主要发现、修改内容、检查结果和下一步。相关产出：

- final/ 下的定稿材料
- final_checklist.md
- manifest.json
- paper_writing_skill.md

同步 `writing_state.json` 和 `revision_log.csv`。在对话中工作时，输出可直接保存的完整内容。

## 完成条件

定稿 PDF 可由对应源码重建，主张与证据、图表和引用一致，版本记录完整。

## Paper Writing State Update

- Current Round / Status：当前轮次与进展状态。
- Source of Truth：采用的稿件、代码和结果版本。
- Completed / Changed Files：本轮完成内容和修改文件。
- Evidence / Checks：证据出处、检查方式与结果。
- Open Issues / Affected Claims：待处理事项及影响的主张。
- Next Round / Next Action：下一轮或需要回查的上游工作。
- Execution Scope：当前工作范围及其完成情况。
