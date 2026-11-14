# Round 0: Project Intake

请执行 Round 0：工程盘点与任务解析。先遵循同目录 [_system_prompt.md](_system_prompt.md) 的任务约定。

## 启动参数

```text
论文主题：<研究主题>
项目根目录：<工程或材料目录>
当前稿件：<主文件与对应 PDF，或待起草>
实验结果：<结果目录与证据索引>
文章目标：<文章类型、目标读者与格式要求>
正文语言：<语言>
输出目录：<独立写作目录>
保护内容：<确认的数字、公式含义、段落与作者决定>
工作范围：<本轮或连续轮次>
```


## 本轮输入

工程根目录；已有 README、配置、代码、日志、报告、稿件及 PDF；目标读者与作者约束。

## 推荐 Skill

scientific-writing。按当前写作问题选择相应 Skill。

## 本轮任务

1. 明确研究主题、文章类型、目标读者、正文语言、篇幅要求和工作范围，沿用作者已经确认的决定。
2. 定位当前主稿、对应 PDF、方法实现、数据与结果版本，记录它们的对应关系。
3. 按内容整理数据、配置、逐样本输出、汇总表、图表脚本和论文入口，建立上下游映射。
4. 汇总已确认事实，将材料缺口和需要核对的版本记入待办，并说明各项影响。

## 输出与保存

将本轮报告保存为 `ROUND0.md`，记录采用版本、主要发现、修改内容、检查结果和下一步。相关产出：

- project_truth.md
- file_inventory.csv

同步 `writing_state.json` 和 `revision_log.csv`。在对话中工作时，输出可直接保存的完整内容。

## 完成条件

权威版本、材料位置与待确认事项明确，可开始核验实验。

## Paper Writing State Update

- Current Round / Status：当前轮次与进展状态。
- Source of Truth：采用的稿件、代码和结果版本。
- Completed / Changed Files：本轮完成内容和修改文件。
- Evidence / Checks：证据出处、检查方式与结果。
- Open Issues / Affected Claims：待处理事项及影响的主张。
- Next Round / Next Action：下一轮或需要回查的上游工作。
- Execution Scope：当前工作范围及其完成情况。
