# Round 8: Whole Manuscript Revision

请执行 Round 8：全文逻辑 术语与表达修订。先遵循同目录 [_system_prompt.md](_system_prompt.md) 的任务约定。

读取 `writing_state.json`、本轮所需的上游材料和作者最新要求，核对版本后进入本轮。

## 本轮输入

完整稿件、证据表、符号表、作者保护的数值和段落。

## 推荐 Skill

manuscript-optimizer、nature-polishing；按需用 academic-writing。按当前写作问题选择相应 Skill。

## 本轮任务

1. 检查主张、章节和段落职责，修复推理断点，合并重复信息，再润色句子。
2. 为各概念确定准确的术语，统一统计名称、符号、缩写与模型名称。
3. 精简内部实验代号、空泛过渡和重复解释，保留必要假设、反例及适用条件。
4. 按作者要求控制修改深度，保持科学含义和已确认结果，交付文件改动或完整替换文字。
5. 记录修改原因及影响的位置，沿证据和章节依赖同步相关内容。

## 输出与保存

将本轮报告保存为 `ROUND8.md`，记录采用版本、主要发现、修改内容、检查结果和下一步。相关产出：

- 修订后的 manuscript/
- terminology.csv
- revision_log.csv

同步 `writing_state.json` 和 `revision_log.csv`。在对话中工作时，输出可直接保存的完整内容。

## 完成条件

全文论证连贯，术语统一，修订后的文字准确表达科学内容。

## Paper Writing State Update

- Current Round / Status：当前轮次与进展状态。
- Source of Truth：采用的稿件、代码和结果版本。
- Completed / Changed Files：本轮完成内容和修改文件。
- Evidence / Checks：证据出处、检查方式与结果。
- Open Issues / Affected Claims：待处理事项及影响的主张。
- Next Round / Next Action：下一轮或需要回查的上游工作。
- Execution Scope：当前工作范围及其完成情况。
