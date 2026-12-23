# DMS-Skill　论文写作与绘图

**用一张主图讲清工作相对 baseline 的优势，再用一张表交代条件、代价和例外。** DMS-Skill 帮助作者把这组证据写进标题、摘要、引言、方法、结果和结论。Codex 调用名为 `$cryo-paper-writing`。

[开始一篇新稿](references/one-page.md) · [设计主图和主表](assets/comparison-brief.md) · [按研究方向选图](references/figure-storylines.md) · [逐篇查范文](references/figure-index.md) · [所有文件及用途](FILES.md)

这套方法来自课题组 **39 篇论文**的写作与图表对读，覆盖 18 篇期刊论文、21 篇会议论文，共 411 幅图、53 张表。重点样本包括 Chang He 署名论文和 Xufeng Kou 通讯论文。署名帮助选样，具体写法从图、句子和段落的关系中归纳。导师明确提出的偏好与范文中观察到的习惯分开记录。

适合动态建模、低温器件与工艺、神经网络、自动化提参、测量、控制和电路系统研究。换方向时先重新确定比较对象、共同约束和独立样本。研究新机理时，可以用两种解释给出不同预测的条件来组织主图。

## 从一张图看它能帮你判断什么

假设新流程在 8 个任务中有 6 个达标，基线有 4 个。论文能否写成“新方法更准确”？先看哪些任务有可比较的误差，再看哪些任务实际通过验收。

<p align="center"><img src="assets/paired-example/recorded.svg" width="390" alt="合成教学例题。七对误差中四对改善，一对持平，两对退化。八个任务里三项双方达标，三项仅本文达标，一项仅基线达标，一项均未达标。"></p>

**教学示例，数据为合成值。** [单栏 PDF](assets/paired-example/recorded.pdf) · [仅看双方通过的跨栏版](assets/paired-example/passed.pdf) · [逐项 CSV](assets/paired-example/pairs.csv) · [灰度预览](assets/paired-example/recorded-gray.png)

| 读图顺序 | 看到什么 | 论文可以怎样写 |
|---|---|---|
| 先读图 b 的全部 8 项 | 新增 3 项，丢失 1 项，净增 2 项 | 共同门槛下，达标率从 50% 提高到 75%，增加 25 个百分点 |
| 再读图 a 的 7 个有效配对 | 横轴为基线，纵轴为本文。斜线下方的 4 个点误差更小。另有 1 项基线超时 | 报告有效配对上的误差变化。保留超时记录，避免把它填成零 |
| 最后只看双方都达标的 3 项 | 误差变化为 −1.1、0、+1.4 mV | 主张聚焦于达标任务增加。共同成功的子集上，配对误差中位差为零 |

**英文结果段示范**

> The proposed workflow met the 5 mV criterion on six of eight tasks, compared with four for the baseline. It recovered three tasks and lost one. Among the three tasks completed successfully by both workflows, the median paired change in MAE was zero.

首句给优势和共同分母，第二句解释净增来自哪里，第三句限定结论范围。[比较设计指南](references/comparison.md)还演示了如何处理跨文献能力表、模块消融和多目标取舍。

## 按现在要做的事进入

| 当前任务 | 建议先打开 | 预期得到的内容 |
|---|---|---|
| 刚拿到实验结果 | [通用框架](references/framework.md) · [一页讨论稿](references/one-page.md) | 中心问题、强基线、关键改动、主图草图和最值得补的一项证据 |
| 导师认为优势看不出来 | [面板设计](references/figure-planning.md) · [图表讨论稿](assets/comparison-brief.md) | 主面板位置、坐标轴与单位、固定条件、定量表、能力表或消融表 |
| 规划整篇论文的图 | [图序示例](references/figure-storylines.md) · [逐图讨论单](assets/figure-plan.md) | 每张图回答什么、先看哪一格、图注写什么、下一段接什么 |
| 整理实验数据并出图 | [制作与导出](references/figure-production.md) · [配对脚本](scripts/compare_pairs.py) | 可编辑矢量图、成稿尺寸、灰度预览、配对统计和图注草稿 |
| 写标题、关键词和摘要 | [标题](references/titles.md) · [关键词](references/front.md) · [摘要](references/abstract.md) | 将方法变化、最强结果和适用条件压缩成题目和摘要 |
| 写引言与方法 | [引言](references/introduction.md) · [第二部分](references/section-two.md) · [第三部分](references/section-three.md) | 从已有工作的适用边界引出改动，安排方法图与第一组验证 |
| 写结果、讨论与结论 | [第四部分](references/section-four.md) · [后续章节](references/section-five.md) · [结论](references/conclusion.md) | 用原值写出改善幅度、代价和适用条件，回到引言提出的问题 |
| 学习组内英文行文 | [逐句写法](references/sentence-style.md) · [原文对读](references/reading-map.md) | 对读主语、谓语、条件、图号、因果强度和段间承接 |
| 选稿型、投稿或修回 | [刊会要求](references/venues.md) · [候选刊会](references/venue-targets.md) · [审稿](references/review.md) · [修回](references/rebuttal.md) | 根据当届要求分配版面，按问题列出证据、修改位置和答复 |

章节编号用于检索范文。实际写稿按研究任务和目标刊会安排，短稿可以合并验证与讨论，长稿可以分多节展开。

## 三个课题组案例

- **[R12　低阈值工艺](references/figure-atlas/R12.md)**　先用图 5 区分同过驱动和同供电，再读图 6 的同频环振仿真。换成室温对照后，温度和器件配置同时变化，结果句也要换比较对象。
- **[R35　物理引导的解耦网络提参](references/figure-atlas/R35.md)**　表 I 保留同样能高度自动化的对手，突出多温提取、统计任务和电路验证的组合。图 8 再说明环振实测如何核验。没有同条件计时时，保留已验证的能力。
- **[R22　MRAM 读出](references/figure-atlas/R22.md)**　固定感放类型，比较模块启用前后的最大误码率，再用读时间、能量、宏面积和辅助供电说明代价。

下载仓库后，用浏览器打开 [baseline-lab.html](assets/baseline-lab.html)。前三组练习据论文标数重新绘制，另三组使用合成数据，分别比较恢复窗与全程、全部任务与共同成功项、同预算与同目标。切换条件时图、表、图注和正文一起更新，可导出 SVG 和 CSV。GitHub 文件页显示 HTML 源码，交互功能在本地运行。

## 在 Codex 中使用

已安装时，在项目对话里直接输入调用名。首次在其他工作区使用时，把仓库内容放在该工作区的 `.agents/skills/cryo-paper-writing/` 下，确保这一层直接包含 [SKILL.md](SKILL.md)、`agents/`、`references/`、`assets/` 和 `scripts/`。保留相对目录结构。已有同名安装时先核对版本。

提供研究问题、已有方法、本文改动、数据或图表位置、验证划分和拟投刊会。缺少的内容可以标为待核。下面三段可分别复制使用。

**先定主图**

```text
$cryo-paper-writing 阅读当前项目的结果表和实验说明。先列最有说服力的优势和一个反例。
给我主图各面板的草图、轴名、单位、对照和固定条件，再给一张配套表。
写英文图注和三句结果段。缺少数据的位置留空，指出最值得补的一项实验。
```

**动态模型只在局部改善**

```text
$cryo-paper-writing 我们只在恢复阶段误差较低。请检查窗口是否预先确定，
两法是否使用相同前史和初态，是否逐步输入真值。规划全程、局部残差和留出轨迹配对图，
再写出证据足以支持的标题与摘要结果句。
```

**按导师关注顺序审稿**

```text
$cryo-paper-writing 先遮住正文逐图检查，判断读者能否看出相对基线的优势和代价。
再检查引言提出的问题是否在结果中得到回答。最后核对摘要和结论的数字、分母和适用范围。
请按影响大小列出图号、段落、修改理由和可以直接替换的英文句子。
```

## 运行绘图示例

日常写作可直接阅读 Markdown。配对出图需要 Python 3.10 或更高版本、Matplotlib 3.6 或更高版本和 Pillow。在仓库根目录运行，输出路径选尚未存在的目录。

```bash
python -B scripts/compare_pairs.py --demo --out ../dms-demo
python -B scripts/compare_pairs.py --demo --scope passed --width-mm 182 --out ../dms-demo-passed
```

使用自己的数据时，每行对应一个独立任务。输入 CSV 的首行如下。

```csv
id,baseline_status,proposed_status,baseline_value,proposed_value
```

状态可填 `pass`、`fail`、`timeout`、`missing`。主指标超时或缺测时留空。按原测试清单保留所有任务。示例输出的 `pairs.csv` 含派生列，作为新输入时只取上述五列并替换为自己的数据。

```bash
python -B scripts/compare_pairs.py --input tasks.csv --metric MAE --unit mV --direction lower --scope measured --condition "Held-out traces at 77 K" --out ../dms-comparison
```

`measured` 比较两法都有有效数字的任务，`passed` 只比较双方都达标且读数齐全的任务。先核对输出的 `report.md` 与 `pairs.csv`，再看 PDF、SVG、彩色和灰度 PNG。脚本面向同一任务、同一判据的配对数据。跨论文比较请用[能力表](assets/comparison-brief.md)。

## 仓库内容与原始资料

| 位置 | 用途 |
|---|---|
| [SKILL.md](SKILL.md) · <a href="agents/">agents</a> | 技能入口、调用名和界面提示 |
| <a href="references/">references</a> | 63 份写作、绘图、审稿指南和精读笔记，另含 <a href="references/figure-atlas/">39 份逐篇图表卡片</a> |
| <a href="assets/">assets</a> | 讨论稿、交互练习、读图页模板、结构化索引与成图样例 |
| <a href="scripts/">scripts</a> | 9 个脚本，负责绘图、页面生成、来源核对和完整性检查 |
| [FILES.md](FILES.md) | 按目录列出全部文件、作用和适用场景 |

**仓库保留写作规则、精读笔记与教学素材。** 39 份原始论文 PDF、原图资源和已生成的本地对读页另存于文献目录。普通写作和六组练习可独立使用。需要回查原页时，按[文献目录说明](references/reading-map.md)配置，避免提交本机私有资料。

```bash
python -B scripts/check_skill.py
python -B scripts/check_skill.py --sources
```

第一条检查仓库内部文件和导航。第二条需要已配置的原始文献和对读页。新增论文沿用稳定的 R 编号，按[范文维护说明](references/venue-examples.md)重新构建和核查。

投稿时以目标期刊或会议当期、对应稿型和阶段的官方要求为准。范文习惯仅供写作参考。TED 和 TODAES 的部分条款仍标有待核项。教学数字不能写入实际论文作为研究结果。
