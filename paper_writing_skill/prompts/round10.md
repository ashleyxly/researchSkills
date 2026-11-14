# Round 10: Figures Citations and Layout

请执行 Round 10：图表 引文与排版核对。先遵循同目录 [_system_prompt.md](_system_prompt.md) 的任务约定。

读取 `writing_state.json`、本轮所需的上游材料和作者最新要求，核对版本后进入本轮。

## 本轮输入

候选稿源码、对应 PDF、BibTeX、最终图表、实际模板与当前格式要求。

## 推荐 Skill

nature-polishing 的布局分支、citation-verifier；数据图按需用 scientific-visualization。按当前写作问题选择相应 Skill。

## 本轮任务

1. 依据项目模板和作者要求确认版式，需要补充格式信息时核对官方来源并记录日期。
2. 核对图与图注的版本、表头与正文的单位、图中文字与算法符号。
3. 检查正文、附录、公式、图表和文献的交叉引用，补齐引用键及参考文献信息。
4. 编译稿件并查看渲染页面，调整溢出、浮动位置、跨页表格和段落留白。
5. 记录检查结果与关键页面预览，为需要继续处理的项目标明文件位置和下一步操作。

## 输出与保存

将本轮报告保存为 `ROUND10.md`，记录采用版本、主要发现、修改内容、检查结果和下一步。相关产出：

- 候选 PDF
- layout_and_citation_checks.md
- 编译日志与关键页面预览

同步 `writing_state.json` 和 `revision_log.csv`。在对话中工作时，输出可直接保存的完整内容。

## 完成条件

页面、图文和引用检查完成，检查记录能定位处理过的问题及后续事项。

## Paper Writing State Update

- Current Round / Status：当前轮次与进展状态。
- Source of Truth：采用的稿件、代码和结果版本。
- Completed / Changed Files：本轮完成内容和修改文件。
- Evidence / Checks：证据出处、检查方式与结果。
- Open Issues / Affected Claims：待处理事项及影响的主张。
- Next Round / Next Action：下一轮或需要回查的上游工作。
- Execution Scope：当前工作范围及其完成情况。
