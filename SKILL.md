---
name: cryo-paper-writing
description: DMS-Skill 通用科研论文写作与绘图。按课题组风格从主图和 baseline 对照组织全篇，设计比较图、定量表、能力表与消融表，写图注和英文结果句，逐节起草或修改标题、摘要、引言、方法、结果、讨论和结论。用于学习范文、适配期刊会议、审稿及修回。适合动态模型、低温器件与工艺、神经网络、自动化、测量、电路及其他实证研究。
---

# DMS-Skill　论文写作与绘图

调用名为 `$cryo-paper-writing`。**先看图能否说明工作逻辑与相对优势，再定章节、段落和句子，最后用标题、摘要和结论核对主张。** 这是用户转述的导师关注顺序。用户指定只写某一节时，内部对照主图，对外交付该节。

## 新稿先让导师看懂一个比较

1. 从[通用框架](references/framework.md)和[一页讨论稿](references/one-page.md)起步。先说清谁在什么条件下遇到困难，旧法已经做到了什么，本文改变了什么，哪项证据足以改变读者的选择。
2. 先给**主图草图和能从图上读出的一句话**。具体到先看哪格、轴和单位、谁与谁比、固定什么、差别能有多大、哪里会失效。需要准确查值、交代成本或横比文献时再给一张主表。图表设计任务用[图表讨论稿](assets/comparison-brief.md)。可以从[六组图表例题](assets/baseline-lab.html)看如何换基线和收窄主张。
3. 以[比较设计](references/comparison.md)判断证据强度。实测或高精度解提供参考，声称更准要有同一参照下的竞争方法。覆盖、精度、速度和可用性各看相应证据。多个因素同时变化时，收益只归于整套配置。机制研究先比较不同解释的预期。
4. 从主图反推图序与正文。前图解释问题和改动，后图检验归因、适用范围、代价或用途。每段回答一个问题，用具体观测或对照得出判断，再把剩下的问题交给下段。图注解释读图所需条件，表注解释分母和例外，正文写变化和工程含义。
5. 沿“引言缺口 → 改动 → 面板与表格 → 结果句 → 摘要、标题与结论”查一遍。主结果和最不利点都回查来源。数字不足时先交布局、数据字段、已能写的句子和最有价值的一项补证。教学数字和别篇结果不得移作本稿发现。

## 按本稿要证明的事选入口

优先读对应行的第一份，再按当前问题展开。不要预先加载全部长篇笔记。切换课题后重新确定研究对象、参考、实验划分、指标、投稿目标和图源。本篇已有的术语、数据、批注和约束继续使用。

| 当前问题 | 先读什么 | 交付时必须分清 |
|---|---|---|
| 动态模型只在一段时间改善 | [恢复窗与预测方式](references/figure-storylines.md#dynamic) · [结论示范](references/conclusion.md) | 全程与局部、预定与探索、逐步真值与自主滚动 |
| 自动化或提参能否说更快 | [有计时](references/figure-storylines.md#automation) · [无计时](references/figure-storylines.md#coverage) · [同预算与同质量](assets/baseline-lab.html#budget) | 同质量总成本、同预算质量、覆盖和人工介入。只有本稿涉及 NN 提参才查[专题](references/neural-reading.md) |
| 低温工艺、器件与电路的收益 | [同约束比较](references/figure-storylines.md#process) · [R12、R22 读数](references/comparison.md) | 同过驱动、同供电、同频、同漏电各回答什么，器件实测与电路仿真分别能写到哪 |
| 机理发现或新观测 | [替代解释](references/figure-storylines.md#mechanism) | 旧理论与新解释在哪个条件分歧，什么观测独立于拟合 |
| 测量、控制、系统、算法或其他课题 | [迁移到新方向](references/figure-storylines.md#transfer) · [按任务选结构](references/framework.md) | 独立单位、共同约束、失效条件和使用者的决定 |
| 要把数据真正画出来 | [成图和导出](references/figure-production.md) · [单栏与跨栏实样](references/figure-production.md#worked) · [配对绘图脚本](scripts/compare_pairs.py) | 先确认可配对。有原始数据才画结果图，保留可编辑源、统计依据和成稿尺寸预览 |
| 投稿、审稿或回复意见 | [目标稿型](references/venues.md) · [新增刊会](references/venue-targets.md) · [审阅](references/review.md) · [修回答复](references/rebuttal.md) | 当届官方要求、建议、范文习惯和作者取舍。逐条区分已完成与待补证据 |

## 按当前写作单元执行

先辨别本节实际承担的任务。短稿按真实边界组织，长稿可有独立讨论和多节验证。新稿默认用中文解释，论文文字按用户要求的语言交付。

| 任务 | 读取内容 | 交付重点 |
|---|---|---|
| 设计整篇论文 | [通用框架](references/framework.md) 与 [一页讨论稿](references/one-page.md) | 一句话主张、对照依据、主图和图序、各节及段落问题、摘要提纲、最关键缺项 |
| 选图、绘图、改图，突出与 baseline 的差别 | [绘图入口](references/figures.md) · [比较与面板设计](references/figure-planning.md) · [图序讨论单](assets/figure-plan.md) | 先给主图草图，再给整篇图序。逐图写为什么画、哪一格先读、对照和固定条件、轴与图例、证据来源、图注、结果句与下一问。实际作图保留可编辑图源并复查最终尺寸 |
| 逐图学习、刊会图版、图注和正文仿写 | [分类与逐图索引](references/figure-index.md) · [重点图文与英文示范](references/figure-focus.md) | 按任务和刊会分别选样本。先看原页图序，再查原图、原注与正文回指。按面板解释比较和代价，分开原有做法、可迁移写法与待核处 |
| 标题和关键词 | [题眼选择](references/titles.md) 与 [检索词](references/front.md) | 区分创新、目标规格和适用条件。题目能指向主图，关键词覆盖读者会检索的核心概念 |
| 摘要 | [从主图写摘要](references/abstract.md) | 先定结果句及比较条件，再写机制、开头与后果。按系统字段或文内要求分别校对 |
| 引言、Introduction、相关工作与贡献段 | [引言的通用写法](references/introduction.md) · [重点对读](references/introduction-focus.md) | 从主图倒推已有工作能做到什么、在哪种条件下仍缺什么、为什么需要这一改动。让每段末句提出下一段能接住的问题，给创新、相对优势及证据各自的落点 |
| 引言后第二部分、实验、方法、原理、架构 | [按文章类型选首节](references/section-two.md) · [重点图文](references/section-two-focus.md) | 先确定引言后的首个实际研究任务。把主张拆到具体段落和面板，写明怎么改、为什么、谁作参照、优势能证到哪 |
| 第三部分、Section III、第二节到第三节、图上怎样体现优势 | [选第三部分结构](references/section-three.md) · [15 篇图文对读](references/section-three-focus.md) | 先接上第二节末段，再确定本节承担设计、机理、验证还是比较。给各段的图、共同条件、参照对象、能下的结论与下一问。区分方法收益、达标和测量吻合 |
| 第四部分、Section IV、结果与讨论、如何用实验和对比图突出优势 | [按第三节末句选任务](references/section-four.md) · [重点样本的图与句](references/section-four-focus.md) · [39 组实验对照](references/section-four-comparisons.md) | 先判断本节承担实现、实验、比较、外推还是结论。按段给衔接、配图、共同条件、读数与主张。分开写仿真和实测、同条件比较和跨配置取舍、收益与代价。关键数字从原图、表脚注复算 |
| 第五部分及后续、长文第六至八节、Discussion、第四节之后还需补什么 | [按上节结尾选任务](references/section-five.md) · [长文中间的实验与比较](references/section-six-seven.md) · [15 篇原图和英文示范](references/section-five-focus.md) · [39 篇首尾对照](references/section-five-endings.md) | 先找第四节留下的疑问。仍需读写方案、误差分析、实测或机理解释时逐段展开。到结尾时选有参照的主结果和适用条件，分开实证、推断与候选设计。保留原有短稿边界 |
| 结论、Conclusion、Summary、结果末段、摘要与结尾如何分工 | [结论专项](references/conclusion.md) · [按任务和刊会选样](references/conclusion-index.md) · [15 篇双版本](references/conclusion-focus.md) | 从引言的问题回到主图中最有区分力的对照，选出能改变读者选择的一句。按实际末段安排实现、比较、验证、代价和边界。只写本稿有依据的优点，按版面给完整段或压缩版 |
| 学导师行文、逐句拆解与英文仿写 | [逐句写法](references/sentence-style.md) | 对读原句的主语与谓语、条件、图号位置、因果强度及下句接续。区分原句、意译和自拟示范，保留新稿自己的事实与推理 |
| 章节组织与文末 | [章节与逐段写法](references/writing.md) | 本段的作用、原文证据、句间衔接、读者下一问。按稿型选用比较、讨论、结论、附录和披露 |
| 比较图、同口径表、能力表、消融与主张核查 | [从图读比较](references/comparison.md) · [可填表格](assets/comparison-brief.md) | 先展示公平对照，再交原值、方向、失败和代价，给图注、表注和能直接采用的结果句 |
| 审稿 | [导师审阅清单](references/review.md) | 优先定位会改变主结论的图或句。分清补实验、补对照、改图或改措辞，给能落地的改法 |
| 学习范文和维护技能 | [逐句与逐图对读](references/reading-map.md) · [分刊分类及归档步骤](references/venue-examples.md) 与 [原文记录](references/corpus.md) | 固定编号、去重、核出处，同刊和跨刊对读，将通用规律、题材特例、投稿要求分别保存 |

## 投稿标准

先核实会议全名、届次、专题或 track、稿型、投稿阶段和提交物。依当届官方文件、指定模板、系统字段和适用通知确定所有格式标准。投期刊时改查该刊对应稿型与阶段的官方说明。未确认的限制标待核。目标未定时先完成科学论证，保留可调整的图文安排。正式写作前看 [分刊与分会要求](references/venues.md)，提交前重查相关官方页面。把官方要求、官方建议、范文观察与本稿取舍分开。

## 原文与交付边界

先选同任务案例，再找同刊会同稿型案例。精读优先查 Chang He 一作 R12、R35，其他署名及 Xufeng Kou 通讯样本按问题选取。署名不代表执笔，样本频次仅是观察。逐段精读、逐句证据和原页位置见[分节对读](references/reading-map.md)。读到实际导师意见后，区分长期偏好和本稿修改。

研究范文时分开原文、意译和自拟英文。交论文文字时去掉教学提示。要求逐节时只做已指定范围。只做技能时把可复用判断、样例和检查方法留在技能内。技能不依赖特定课题的真实稿件或数据。只有查看原件才需[配置本机文献目录](references/reading-map.md)，可用[检查工具](scripts/check_skill.py)核对文件和定位。

[仓库使用说明](README.md) · [文件与用途索引](FILES.md)
