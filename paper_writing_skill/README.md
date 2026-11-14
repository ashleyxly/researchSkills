# Paper Writing Skill

从项目文件、实验结果和研究记录出发，完成论文起草、修订与定稿。

## 快速开始

将 `paper_writing_skill/` 放入项目目录，向助手提供以下指令：

```text
请读取 paper_writing_skill/prompts/_system_prompt.md，
按照 paper_writing_skill/prompts/round0.md 开始论文写作。
项目目录：<项目路径>
当前稿件：<主文件和 PDF，或从初稿开始>
实验结果：<结果索引或输出目录>
目标：<文章类型、读者、正文语言>
写作输出：paper_writing_skill/outputs/<project-id>/
已确定内容：<结果、公式、术语与作者决定>
执行范围：<当前轮次或连续轮次范围>
```

也可以通过 [project-to-paper Skill](skills/project-to-paper/SKILL.md) 启动。该文件夹可放入所用代理支持的 Skill 目录。

## 十二轮流程

| Round | 工作 | 主要产出 |
| --- | --- | --- |
| [0](prompts/round0.md) | 工程盘点与版本确认 | 文件索引、项目事实、写作状态 |
| [1](prompts/round1.md) | 实验核验与证据登记 | 主张证据表、补充计划 |
| [2](prompts/round2.md) | 科学问题与贡献 | 中心问题、主结论、适用范围 |
| [3](prompts/round3.md) | 章节与图表规划 | 章节提纲、图表计划 |
| [4](prompts/round4.md) | 方法与理论 | 方法正文、公式、算法 |
| [5](prompts/round5.md) | 实验结果与分析 | 结果正文、表格、图与解释 |
| [6](prompts/round6.md) | 引言与相关工作 | 引言、背景、文献定位 |
| [7](prompts/round7.md) | 标题、摘要与结论 | 与全文一致的概括 |
| [8](prompts/round8.md) | 全文逻辑与表达 | 结构、术语和行文修订 |
| [9](prompts/round9.md) | 附录同步与篇幅 | 配套证明、细节和精简正文 |
| [10](prompts/round10.md) | 图表、引文与排版 | 页面检查和候选 PDF |
| [11](prompts/round11.md) | 一致性终检 | 同版本论文定稿材料 |

每轮包含输入、适用 Skill、任务、输出、完成条件和状态更新。根据现有材料选择起点；连续任务按阶段依赖推进。

## 文件结构

```text
paper_writing_skill/
├── README.md
├── MANIFEST.json
├── prompts/
│   ├── _system_prompt.md
│   └── round0.md ... round11.md
├── templates/                    # 状态、证据、图表与修改记录
├── references/                   # Skill 分工、修改依赖、示例
├── skills/project-to-paper/      # Skill 入口
├── codex_result/                  # 本地代理操作指南
├── web_result/                    # 网页对话操作指南
└── outputs/                       # 按项目保存写作结果
```

## 持续修改

```text
读取 paper_writing_skill/outputs/<project-id>/writing_state.json，
按照 paper_writing_skill/prompts/round4.md 完成方法章节。
沿用已确认的结果与符号，直接更新指定稿件。
保存 ROUND4.md，并同步修改记录和写作状态。
```

状态记录当前版本、已完成内容、待处理问题与下一步。方法、数据、主张或图表发生变化时，按 [修改依赖](references/revision_dependencies.md) 同步相关章节。

## 使用资料

- [全局提示词](prompts/_system_prompt.md)
- [本地代理操作指南](codex_result/paper_writing_skill_codex.md)
- [网页对话操作指南](web_result/paper_writing_skill_web.md)
- [Skill 分工](references/skill_mapping.md)
- [使用示例](references/examples.md)
- [空白工作模板](templates/README.md)

## 结果保存

```text
outputs/<project-id>/
├── writing_state.json
├── project_truth.md
├── claims_evidence.csv
├── figure_plan.csv
├── terminology.csv
├── revision_log.csv
├── ROUND0.md ... ROUND11.md
├── manuscript/
├── paper_writing_skill.md         # 定稿入口与核验记录
└── final/                        # PDF、源码、图表、文献与版本清单
```

已有论文工程可继续使用其目录结构，在写作状态中记录对应文件位置。
