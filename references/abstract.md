# Abstract 精写课　让读者记住一项优势

先锁定 [当届会议或本刊的官方要求](venues.md)。对每个提交位置逐一记录长度单位、上下限或指定长度、段数、匿名、缩写、引用、公式、关键词和提交方式。系统摘要、PDF 摘要、digest、图形摘要、Impact Statement 各自核对。只有同一段被要求复用时才保持逐字一致。无明确目标时先写证据完整的一版，不设假想的 150 词标准。

从 [论文主张](framework.md) 确定最重要的发现。需要范例时按贡献类型查 [摘要及开篇对读](abstract-cases.md)。摘要让读者读完就能说出研究对象、核心改变或观察、最有力的证据和实际意义。

## 先填三行，再写第一句

1. **读者最应记住的结果**　性能论文写基线值、本文值、统计单位、共同条件和代价。现象论文写原有预期、实际观测及能区分解释的条件。主证据应兑现题名承诺。
2. **促成这一结果的关键一步**　交代哪种观察、实验、推导或改动使结论成立。去掉“novel”“effective”“accurate”后仍能辨认贡献。
3. **结果改变的判断**　说明哪条认识得到修正，或读者现在能在什么条件下做出何种选择。

先拟结果句，再写机制句、开头和结尾。按逻辑重新排序。短摘要也要给重要的比较条件。用户要先写摘要时根据现有数据写可核实的版本，主图改变后同步回改。

## 把主图写成一段话

**第一步，先用中文填完一句可以被证伪的话。** 在哪些共享条件下，相对什么参照，本文把哪个对象的什么量从多少变到多少，付出了什么代价。写出证据位置。已有工作和本文来自不同器件、数据、工艺或预算时把比较改成限定范围的并列。缺公平基线，优先报告经过检验的新增能力。

**第二步，选择起点。** 读者熟悉任务就从做出的模型、工艺或电路写起，参照 R35、R12。原有方法只在特定条件失效时，先交代“原方法在什么条件管用，换了什么条件导致何种后果”，参照 R25。若为何值得测量还需要解释，参照 R24 把场景缩到一个尚未验证的量。开头每个名词都应在方法或结果中再次用到。

**第三步，写出差异发生在哪一步。** 机制句接住开头已经出现的对象，写一项可复现动作以及它改变的量。R35 从框架落到网络如何分组，R10 从流程落到单元库，R05 从共享模型分别落到两个电路。看不出与基线第一次分歧的位置时回到方法图。只有结构图时写设计意图。要声称因果，检查有没有只改变该项的对照。

**第四步，把最有分量的比较写成读者能复述的结果。** 主语优先是被测对象、原型、模拟、模型或已选方案。把比较对象、固定条件、分母放在数字旁。先写一个主结果，必要时补一个验证或代价。两路输出不同就分句，样片、库、单元的分母不同就分句。压缩先删背景套话、重复题名、无关模块，再删次要数字，优先保留会改变结论的条件。

**第五步，写到证据最后到达的位置。** 方法改变了哪个设计判断、扩大了哪个已测边界、发现了哪条原解释遗漏的关系？如果结果句已经答完，就在数字或适用范围处结束。只有预测结果时避免把部署收益写成事实。

| 工作类型 | 起笔后最需要补的一步 | 应给的主结果 | 容易夸大的地方 |
|---|---|---|---|
| 低温器件／工艺 R12、R30 | 旧方法在哪个温度或几何下出现偏差，哪项工艺量控制它 | 同极性、尺寸、偏置下的新旧值，再补代价 | 局部阻值降低不必然改善整体延时 |
| 动态模型／自动提参 R13、R35 | 明确网络输出是参数、曲线还是状态量，说明如何送回原模型 | 用独立器件或条件回代验证。若主张动态行为，再验波形、频率或瞬态 | 静态拟合本身不能保证动态准确。多温拟合需与留出温度验证分开 |
| 设计自动化 R10、R25 | 固定可用信息、预算和评价协议，写清改变的设计动作 | 同批方案通过数、失败或误放，再给下游代价 | 内部消融只支持相应的局部判断 |
| 双模块或系统 R05、R17 | 指明哪个子模块改变了哪个可观测量 | 两路分别报条件和来源，最后回到系统测试 | 实测、后仿、理想参考分开标 |
| 表征或机制 R24、R32、R33 | 从旧观测无法区分的解释引出第二种测量 | 具体在哪种条件下观察到差异，哪些解释仍可成立 | 机制推断保留相应语气，不为追求优势硬加排行榜 |

## 三个短摘要的句序

| 位置 | R12 工艺 | R13 现象与模型 | R10 设计自动化 |
|---|---|---|---|
| 起句 | 简短报告工艺、节点和用途，目标值由标题承担 | 实验与建模并列，给节点和对象 | 流程与目标先出现 |
| 第二句 | 两个可控制造量共同处理低温阈值漂移，Fig. 1 | 多尺寸转移曲线揭示两项参数的几何依赖，Figs. 1–2 | 说明器件模型经标准单元进入现有设计流程，Figs. 1–5 |
| 主结果 | 第三句聚合阈值、SS 和驱动，对照同温参考，Figs. 2–5 | 第三句前半由观察导向共享参数，Figs. 3–4 | 第三句用后仿结果落到设计，核对 Figs. 6–8 与表 I 的不同层次 |
| 意义 | 第四句把变异、低压与 RO 功耗连接，Fig. 6 | 最后半句以可能用途收束 | 结果句本身承担意义，无需再说前景广阔 |

**保留结构，主动改进表达。** R12 的 RO 应在新稿同类位置标 simulated。R13 给出“观察 → 模型”的自然转折，若已有误差数据可将模型验证独立成句。R10 的应用句要按统计对象拆清库级和处理器级指标。R05 双模块适合两句对称表达，两个温度系数都配上对象和修调条件。

## 选一个开头

- 有明确交付物且读者已熟悉瓶颈，学 R12。*We present a cryogenic compact model that accounts for the joint effects of gate geometry and temperature on [observable].*
- 有反常观察，学 R13 的实验起点。*At fixed [bias], the ordering of [devices] reverses as [condition] changes.* 只有出现可重复反转时才用 reverses。
- 有明确的决策失效，先说它为何重要。*A small error in a predicted delay can change which transistor width meets a timing constraint.* 下一句马上说怎样处理。
- 长文有多个独立机制，学 R06、R07。总问题一句后按物理或数据传递顺序组织，每一项对应正文的一节和一组证据。没有三项独立贡献就不凑 First/Second/Third。

## 中间两句怎样放优势

| 抽象初稿 | 补入后读者能验证的东西 |
|---|---|
| We propose an accurate neural model. | *The network uses [measured feature] to predict [quantity] for [held-out unit].* 说清凭什么多知道一件事。 |
| Our method significantly outperforms previous methods. | *At the same [budget], [method] reduced [metric] from [baseline] to [result] across [N independent groups].* 同句保留比较依据。“显著”需要相应检验。 |
| The proposed method improves robustness. | *At [condition], [a of N] designs met both [constraints], compared with [b of N] under [baseline].* 若有误放，补充计数。 |
| The method has broad application prospects. | *This allowed [specific decision] at [operating point] while maintaining [constraint].* 没有下游验证时就停在已测能力。 |

以上为可选句法，方括号仅供构思。完成稿必须换成实物、动作和已核实数据。读者要能在同一句辨认谁优于谁、好多少。避免把同一事实同时写成倍数、相对百分比和绝对差。

## 把优势补回结果句

以下为依据原文重写的教学句，稿内不保留图号。

**R05，Fig. 5b。** 只给 34.51 ppm/K 时读者知道绝对水平。加上未修调这条同源对照才能读出修调改变了什么。

> At a load current of 1 mA, trimming reduced the measured temperature coefficient of the regulator from 53.84 to 34.51 ppm/K over 30–298 K.

主语是修调动作。若新稿主张的是整个建模方法优于既有流程，仍需两种流程的公平对照。不能把全部修调收益归功于建模。

**R10，Figs. 6、8 与 Table I。** 当门级和处理器级的两个数字挤到一起，改用两个主语。

> Across 17 logic gates, the 77 K cells reduced the mean energy–delay product by 27% relative to the 298 K low-threshold-voltage cells. In processor post-layout simulations, the maximum clock frequency increased from 500 MHz at 298 K to about 667 MHz at 77 K.

这里比较了温度和单元选择都不同的方案。若要写具体优化算法贡献了多少，再补同温同库消融。若压缩后只能留一句，按题目所承诺的评价层级选择。

**R02，CICC 2025 的 75 词练习。** [当届作者指南](https://www.ieee-cicc.org/2025archive/2025-cicc-author-submission-guidelines/) 要求提供 75 词摘要。原 PDF 没有独立摘要。以下为根据第 1 页和 Figs. 2–5、7 新写的教学文本，按空白分词 75 词，真实提交按系统计数。

> We present a CMOS temperature sensor that operates from 10 to 410 K. A ratio derived from drain currents at three gate biases tracks the threshold voltage of a PMOS transistor. The sensor uses separate calibration points at 10 and 300 K for the two temperature regions. Measurements on 32 chips fabricated in 0.13-μm CMOS show errors from −0.9 to +1.1 K (3σ), corresponding to a relative inaccuracy of 0.5% across the full temperature range.

逐句删改时，第一句给量程，第二句说明为何选三个偏置点，第三句保留两段各自的校准成本，第四句把样本数、误差方向和 3σ 绑定。要进一步突出相对优势，先核对 Fig. 6 中其他传感器的校准、温区和统计定义。原文只能支持并列时保留量程和误差，不强行计算改善率。

## 摘要的结果，哪一项应该留到结论

并排读[结论专项](conclusion.md)中的 R12、R35。给初读者的摘要说明任务、方法和结果范围。结尾把主图支持的判断交给使用者。两处可选不同指标，若复用同一个数字，核对基线、样本、固定量、误差定义和仿真或实测来源。压缩时先删重复背景，留下会改变结论的条件。

## 摘要与图的双向校验

直接对着[主图和主表](comparison.md)核对。局部胜出把时间窗写进结果句，只有功能横比写已验证的能力组合。涉及达标率先核总数，再说明耗时或误差是不是只来自共同通过的子集。对读[六个例题](../assets/baseline-lab.html)的最后一句。

并排看[摘要与结尾的取舍](section-five-endings.md)。摘要可用最能说明工作值得读的结果，结尾可改选最能指导设计的量。R12 从环振仿真退回阈值权衡，R10 从两级指标收窄到处理器，R35 从误差与电路核验回到任务组合。重复的指标须维持对象、统计范围、条件和证据性质。

给草稿每句后暂挂“图号、面板、数据性质、分母”。逐句审查：

- 开头的局限是否在图中看得到，或有经核实的原始文献支撑？
- 方法句是否解释了差异的来源？有多处同时改动时用整套方法作主语。
- 结果句是否保留最强公平基线？原生求解器通常提供参考值，另一个预测方法才是精度对手。
- 数字指单个对象、成对样本、样本总体还是完整系统？模拟结果写 model predicts 或 simulations show。芯片实测才用 measurements on fabricated devices。
- 结尾能否落在主图的可用区间、决策或实际代价？如果一句话可贴在任意论文末尾，删除。
- 标题是否过宽，关键词是否有正文支撑，结论是否保持同样的条件和比较方向？最后删去工作标记，朗读一次。
