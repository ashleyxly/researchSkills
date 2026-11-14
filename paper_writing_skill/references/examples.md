# 使用示例

## 从实验工程开始

以时间序列预测研究为例，工程材料可以组织为：

```text
forecasting-project/
├── src/                       # 模型与评估实现
├── configs/                   # 数据划分和实验配置
├── results/
│   ├── metrics.csv            # 评估结果
│   └── runs/                  # 逐次运行记录
├── analysis/                  # 聚合与作图脚本
└── manuscript/                # 论文源码
```

启动指令：

```text
读取 paper_writing_skill/prompts/_system_prompt.md。
请基于 forecasting-project/ 完成 Round 0—3。
目标是面向机器学习研究者撰写一篇方法论文，正文使用英文。
定位实验设置和结果来源，核验评价指标与比较口径，
然后提炼研究问题、主结论、章节提纲和图表计划。
结果写入 paper_writing_skill/outputs/forecasting/。
```

## 从已核验结果起草正文

```text
使用 Round 4 和 Round 5 起草方法与实验章节。
依据 src/ 中的实现与 configs/ 中的设定说明方法，
从 results/metrics.csv 提取主要结果，
为每项比较说明目的、测量结果与适用范围。
将正文写入指定稿件，更新 claims_evidence.csv。
```

## 对完整初稿做局部修订

```text
使用 Round 8 修改实验章节。
保留已核验数字、公式含义和比较条件，
调整段落顺序，使每段围绕一个实验问题展开。
统一指标名称，精简重复解释，并同步涉及的图注。
```

## 完成论文定稿

```text
使用 Round 10—11 核对当前候选稿。
检查正文、附录、图表、算法、符号和引用的一致性，
编译并查看关键页面，整理同版本 PDF 与源码，
将证据索引、版本清单和检查记录写入 final/。
```
