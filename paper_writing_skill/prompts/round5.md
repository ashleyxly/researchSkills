# Round 5: Results and Analysis

请执行 Round 5：实验结果与科学分析。先遵循同目录 [_system_prompt.md](_system_prompt.md) 的任务约定。

读取 `writing_state.json`、本轮所需的上游材料和作者最新要求，核对版本后进入本轮。

## 本轮输入

核验后的结果表、数据与实验协议、匹配对照、消融、图表计划及最新方法。

## 推荐 Skill

scientific-writing；数据图按需用 scientific-visualization。按当前写作问题选择相应 Skill。

## 本轮任务

1. 说明实验设置和比较口径，围绕研究问题安排结果段落。
2. 每段交代比较对象、关键测量、回答的问题和科学解释，组织总体表现、困难条件、模块作用与稳健性证据。
3. 从核验后的表格提取数字，核对单位、聚合方式和不确定性，使结论强度与统计或机制证据相匹配。
4. 用数据脚本生成数值图，保留输入与参数；图注交代样本量、误差和单位。用概念图说明方法结构。
5. 交付实验与分析正文、表图及更新后的证据映射。

## 输出与保存

将本轮报告保存为 `ROUND5.md`，记录采用版本、主要发现、修改内容、检查结果和下一步。相关产出：

- manuscript/ 中的实验与分析章节
- figures/ 与 tables/
- 更新后的 claims_evidence.csv 和 figure_plan.csv

同步 `writing_state.json` 和 `revision_log.csv`。在对话中工作时，输出可直接保存的完整内容。

## 完成条件

正文、数字和表图一致，每项比较都回答明确的研究问题。

## Paper Writing State Update

- Current Round / Status：当前轮次与进展状态。
- Source of Truth：采用的稿件、代码和结果版本。
- Completed / Changed Files：本轮完成内容和修改文件。
- Evidence / Checks：证据出处、检查方式与结果。
- Open Issues / Affected Claims：待处理事项及影响的主张。
- Next Round / Next Action：下一轮或需要回查的上游工作。
- Execution Scope：当前工作范围及其完成情况。
