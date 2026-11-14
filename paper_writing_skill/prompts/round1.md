# Round 1: Evidence Audit

请执行 Round 1：实验核验与证据登记。先遵循同目录 [_system_prompt.md](_system_prompt.md) 的任务约定。

读取 `writing_state.json`、本轮所需的上游材料和作者最新要求，核对版本后进入本轮。

## 本轮输入

ROUND0.md、权威版本记录、原始或缓存结果、指标脚本、数据划分、baseline 与运行配置。

## 推荐 Skill

scientific-writing。按当前写作问题选择相应 Skill。

## 本轮任务

1. 为关键数字建立“正文主张 → 汇总表 → 分析脚本 → 样本输出 → 数据与配置”的来源链。
2. 核对独立样本、排除规则、聚合单位、指标方向、模型组合、实验重复数与不确定性。
3. 根据实验记录区分开发、校准和测试用途，核对比较对象、计算预算及配置选择依据。
4. 复用现有检查确认数据和分析的一致性；对证据缺口给出最小补充方案、成本及影响的主张。
5. 将结论标记为充分支持、部分支持或待验证，保留负结果和混合证据。

## 输出与保存

将本轮报告保存为 `ROUND1.md`，记录采用版本、主要发现、修改内容、检查结果和下一步。相关产出：

- claims_evidence.csv
- evidence_gaps.md

同步 `writing_state.json` 和 `revision_log.csv`。在对话中工作时，输出可直接保存的完整内容。

## 完成条件

关键数字可追溯，统计口径和比较条件清楚，主张的证据状态已经登记。

## Paper Writing State Update

- Current Round / Status：当前轮次与进展状态。
- Source of Truth：采用的稿件、代码和结果版本。
- Completed / Changed Files：本轮完成内容和修改文件。
- Evidence / Checks：证据出处、检查方式与结果。
- Open Issues / Affected Claims：待处理事项及影响的主张。
- Next Round / Next Action：下一轮或需要回查的上游工作。
- Execution Scope：当前工作范围及其完成情况。
