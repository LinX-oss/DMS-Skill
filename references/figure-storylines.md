# 换到自己的工作怎样排图

[选主图与读数](figure-planning.md) · [范文索引](figure-index.md) · [单幅图序单](../assets/figure-plan.md) · [主图和三种表](comparison.md) · [切换对照条件](../assets/baseline-lab.html)

下面是把范文的组织方式迁移到新研究的**设计示范**。每行是待回答的一个问题，可合并、拆开或换序。方括号待本篇数据填入，连同英文句子都要重新核实。图号按示范稿内部编号，不沿用范文数值。

<a id="dynamic"></a>

## A　Dynamic Models　预测历史依赖是否有价值

### A1　先定时间窗和预测方式

| 出图前锁定 | 图和表上如何交代 | 对结论的影响 |
|---|---|---|
| 事件与窗口 | 给触发点、起止、单位和端点归属。按物理时间常数、规格或电路采样时刻确定，注明是否在看测试结果前固定 | 事后发现最优时间段时，先写探索性观察。冻结窗口后用独立轨迹复核，再写可复现优势 |
| 同样的信息 | 在方法图标出真实历史、预热长度和初态来源。用时间箭头区分每步输入真值的一步预测、只初始化一次的连续滚动、定期重置和在线观测校正 | 用真实历史的一步误差不能代表长期自主预测。部署确实有在线反馈时让基线获得同等观测，列明延迟和更新周期 |
| 训练和留出 | 先按器件、批次、工况或完整轨迹划分，再从组内切窗。归一化、阈值和选模只用允许的数据。时间外推保留先后顺序，防止相邻窗口共享测试标签 | 同一轨迹切出的重叠片段不能用作独立重复。分开报告已见数据重放与跨轨迹、跨器件、跨温度验证 |
| 局部和全程 | 主图保留完整时轴，并标出恢复窗和稳态。对每条轨迹同时算窗内、全程和必要的窗外指标，再按同一批对象配对 | 优势仅在某段时，题目和摘要点明该段。没有全程数据时说明所测区间，勿宣称长期改善 |

**可复核的汇总方式。** 令每个采样点误差为预测减参考。计算时间加权 MAE 时，将绝对误差对该区间按时间积分再除以时长，记录边界插值办法。等距且等权的离散样本可直接平均。合并互不重叠的两段时按有效权重求平均。RMSE 先合并平方误差再开方。若各轨迹长度不同，要区分每条轨迹等权与所有采样时长等权。

### A2　把最可能失分的区间留在图上

**最强问题**　在终点偏置相同、先前激励不同的一对轨迹中，旧模型在哪个事件后失去辨识能力？把两条真实响应的分离与两种模型各自的预测误差区分开。若旧模型本身也包含记忆，比较同一组历史上的误差与状态演化，不预设旧法会失败。

借 [R22 图 10](figure-atlas/R22.md) 的共用时间轴、[R32 图 3](figure-atlas/R32.md) 的事件定位、[R13 图 4](figure-atlas/R13.md) 的同轴旧新模型、[R06 图 6](figure-atlas/R06.md) 的配对差。以下动作来自研究设计，范文没有替本研究验证结果。

| 问题 | 画面安排 | 正文首引与下一问 |
|---|---|---|
| 1 旧模型会遇到什么输入 | 同一横轴叠两种历史激励，图中画清预处理、初态、共同读取窗和时间原点。下方保留两条实测响应 | 先说明相同终点为什么可能得到不同输出，再指向有辨识力的那一段。若参考信号未显出分离，收窄“历史效应”主张 |
| 2 新模型在哪里保留了信息 | 左边旧状态更新，右边只突出新增项。用相同符号追踪一条输入如何改变状态，箭头标出预测到观测的接口 | 新增状态应改变哪个边沿、峰或恢复段？给出可证伪预测，引出同任务的对照 |
| 3 主图怎样让差异不能被平均值遮住 | 上中下共用时间，按历史 A、B 分两列。原始输出与有符号残差分层，局部标出超限区间。下图示例 | 先读某一历史下在同一参考上的偏差，再检查另一历史。给出预测没有改善的位置和时间 |
| 4 是否只对这一条轨迹有效 | 以一条独立轨迹或器件为一点，横轴旧法误差、纵轴本文误差，画等值线。另图按波形、温度、步长分组，给未收敛数 | 说明独立划分、训练与外推范围。报告有多少组改善、最差组在哪里。必要时对同一器件的重复轨迹分层汇总 |
| 5 更准能改变什么 | 选与使用场景有关的一个量，如过冲是否越限、稳定时间或积分能量。在相同误差限下列求解时长与失败 | 交代计算代价。没有下游任务时，以适用范围和最难条件收束 |

**主图草图。** 两列共享模型线型和横轴。同一物理量的行共用量程。只画实有的轨迹。

| 左列　历史 A | 右列　历史 B |
|---|---|
| (a) 输入 u(t)，着色共同读取窗 | (b) 相同终点，改变先前激励 |
| (c) 观测点、基线虚线、本文实线 | (d) 同对象同编码，放大争议事件 |
| (e) 两种模型的预测减观测，标零线和容差 | (f) 保持同一纵轴，用标记对齐恢复时刻 |

把两列压成单栏时先保留同一时间窗，两个历史改分上下整组，或把输入移到图 1。若时间分辨率不同，报告同步依据、重采样与插值办法，保留真实延迟。误差按每条轨迹算，非均匀时间采样需说明权重。比例误差在过零附近要给绝对误差或适合任务的归一化。区分模型初态如何设置与历史怎样产生不同内部状态。

**图注示范**

> Responses to two input histories at [temperature and load]. (a), (b) Applied waveforms with a common read interval. (c), (d) Measurements, baseline predictions, and predictions of the state-dependent model. (e), (f) Signed errors relative to the same measurements. Shading marks [time window or tolerance].

**正文示范**

> Although both inputs reach [bias] at [time], the measured responses differ by [value and unit] during [interval]. The baseline [specific observation] in Fig. 3(d). Over the same interval, including [state term] changes the peak error from [A] to [B] [Fig. 3(f)]. Figure 4 tests whether the difference persists on [held-out trajectories].

第三句若没有单项消融，主语改成 *the full model*。只有一条波形时保留个例，不写成跨条件规律。

**另一种收尾。** 仅恢复窗变好而其余时段变差时，交代受益的任务和窗口外的损失。先放两行按轨迹配对的短表，列出预定窗口、整条轨迹、单位、共同样本和重置方式。句首直接限定预测方式。

> During free-running prediction, the model reduced [error] in the prespecified [start, end) recovery interval on [k] of [N] held-out traces. Over the full record, [error] increased from [B] to [P] because [verified contribution to the aggregate, if known].

若没做分解，删去原因。与[结论练习](conclusion.md)配读。可在[恢复窗例题](../assets/baseline-lab.html#dynamic)核对为何只改一个时间窗就会改变主张。

<a id="automation"></a>

## B　自动化、参数提取与神经网络　区分准确、速度和覆盖面

**最强问题**　面对同一批任务，方法以多大代价交付多少可用结果，在哪些失败情形仍需人工？选择准确率、处理时间或覆盖范围中证据最强的一项作为主图任务，另两项用来约束或界定。

### B1　有同口径计时或共同预算

[切换同一张图的两种读法](../assets/baseline-lab.html#budget)。固定调用数，在同一竖线上读两法验证误差。固定质量目标，在同一横线下找两法第一次记录到达标的检查点。若记录仅每隔十次保存一次，给出检查点差距。未连续记录的首次达标时刻保持未知。

| 次序 | 面板安排 | 要交给读者的判断 |
|---|---|---|
| 共用输入与输出 | 画出基线和本文共用的数据入口、第一次分岔、共同验证器、拒收与回退路径。把相同步骤画一次 | 谁必须做哪些操作，什么才算完成一个任务。仿 [R35 图 1、4](figure-atlas/R35.md) 的对应，不复制其不等的训练坐标 |
| 方法差别 | 单体、仅改预处理、仅改分组、完整方法按实际实验展开。容量、训练样本、停止准则和调参预算另列 | 能隔离哪项贡献。只比较两套组合时保留整套差别，不抽出某一支路归因 |
| **同一任务主图** | (a) 达到同一精度阈值的累计通过率对时间或调用数。(b) 同预算下的成对误差与等值线。(c) 失败或退回的任务数。(d) 计算、人工、复核各段耗时 | 在相同预算与相同目标两种读法下结论是否一致。可借 [R10 图 8](figure-atlas/R10.md) 的两方向和 [R18 表 I](figure-atlas/R18.md) 的两列 |
| 实物或下游 | 典型曲线加全组统计，再画系统任务、异常样本和改动后结果。模型卡、算法日志或器件数据的来源分开 | 训练误差小能否转为器件或系统误差小。借 [R09 图 6、19](figure-atlas/R09.md) 和 [R35 图 8](figure-atlas/R35.md) |
| 方案定位 | 单列对照表。任务、温区、自动化程度、需手工输入、训练和运行、任务验证、失败处理 | 外部方法没报计时，以“未报告”保留。只有功能对照时，把主张收回覆盖面 |

**比较顺序。** 先锁任务清单与验证阈值，再按同一清单跑双方。把总任务数 N、按时通过数、超时数、失败数、人工干预数放在一起。画时间到通过率时，横轴必须是可复算的累计时间，预算截止仍未通过的任务保留在分母。另报成功样本耗时分布时注明条件。若离线训练成本需要摊销，分别画一次性准备成本和随任务数增长的成本，再给摊销假设。不能用未计准备成本的一次推理与含全部人工的旧流程直接求倍数。

**图注示范**

> End-to-end results on [N] identical tasks under [budget and hardware]. (a) Fraction meeting [criterion] by elapsed time. (b) Paired task errors at [budget]. (c) Outcomes at the deadline. (d) Time spent on preparation, execution, and verification. Timed-out tasks remain in the denominator in (a).

**正文示范**

> By [deadline], [n₁] of [N] baseline tasks and [n₂] of [N] tasks using [method] meet the same acceptance criterion [Fig. X(a)]. The difference is concentrated in [task group], where [observable finding] [Fig. X(b)]. Of the [n₃] remaining cases, [n₄] require [specific intervention].

若当前只有训练日志，先交结构与优化曲线，写 *The training loss reaches [value] after [epochs].* 在补齐同目标的总耗时前，标题和摘要都不写加速倍数。估计参数分布时，区分有限测试点上的角点包络、失配统计和指定覆盖概率。

**端到端计时怎样入表。** 先固定同一可用结果的标准。按方法记录硬件、线程、并发、冷启动或热启动、软件版本、精度阈值、计时起止、截止与重复次数。两侧都注明包含项和排除项。

| 成本段 | 常见漏项 | 推荐呈现 |
|---|---|---|
| 一次性准备 | 数据生成或 TCAD/SPICE 调用、标注、人工建库、搜索超参、失败训练和最终训练 | 首次完成成本与已准备好后的每任务开销分开。共用的既有数据注明来源 |
| 每个任务 | 读入、预处理、推理、求解、模型卡回代、独立验证、返工与重试 | 报告到首次通过同一验证器的实耗时。并行重叠段按时间戳合并，不能把核时相加当作墙钟时间 |
| 未完成与人工干预 | 超时、求解失败、拒绝、需人修正、回退到旧流程 | 对全体任务画截止时完成数，成功样本的配对耗时另列。调度排队、人工工时与机器时间标清口径 |

串行且准备可复用时，可用 T(M) = 准备时间 + M × 每任务平均时间，标明 M 的支持范围、成功率和复用假设。求两条总时间线的交点前先查分母、斜率方向与正的可行任务数。并行或分批运行优先给实测曲线。任何摊销估算要与实测分开。只比较调用数时，横轴写调用数，不能把节省的调用换成未经验证的时间。

<a id="coverage"></a>

### B2　没有公平计时，用已验证的覆盖和失败来组织

先判断数据来自同一批任务，还是来自不同论文。两种来源用不同图表。

| 面板 | 有统一测试 | 只有论文公开资料 |
|---|---|---|
| a 范围 | 温度 × 尺寸、任务 × 工况等网格，保持同一排序。标双方过、仅本文过、仅基线过、均未过、缺测 | 任务、条件与验证层级做能力表。原文没报标 NR，不据勾选数算通过率 |
| b 准确 | 共同有效任务的成对误差或同一验证器下的回代结果，保留等值线与阈值 | 本文与独立观测对照，报告偏差和量程。没有同条件对手时只谈吻合 |
| c 代价或用途 | 失败类型、需要人工介入的步数、回退分布或下游核验。各有记录才画 | 说明新增能力在哪个对象得到验证。例如 R35 的 Table I 定位能力组合，Fig. 8 承担环振实测对照 |

**查分母。** 计划 N 项，双方结局都已知 J 项，双方达标 H 项。净增加通过数 = 仅本文通过 − 仅基线通过。结局完整时 J = N。存在单方缺测时，把下面两句的总体换成双方结局已知的 J 项，保留 N 和未配对结果。误差、时间等指标逐列列出有效配对数 K，注明是否要求双方达标。只有原有通过项全部保住时才可说覆盖包含原集合。多个条件有不同权重时，顺带报不加权计数。不同论文的任务清单不能拼成一批样本。

> **Caption.** Outcomes under a common [criterion] across [N] tasks. (a) Matched task outcomes by [condition]. (b) Paired errors for the [K] tasks with valid measurements under [rule]. (c) Cases requiring manual intervention.
>
> **Text.** [Method] met [criterion] on [P] of [N] tasks, compared with [B] for [baseline]. It recovered [g] previously unsuccessful cases and missed [l] cases completed by [baseline]. The gains were concentrated in [verified region].

没有人工记录就换成失败或下游图，并同步改图注。只具备能力表时改用[两句范围写法](comparison.md)及[R35 精读](neural-reading.md)。[覆盖例题](../assets/baseline-lab.html#coverage)展示如何把新增和丢失都写进结果。

<a id="process"></a>

## C　工艺与低温器件　分清调节、同线收益和设计价值

借 [R12 全篇](figure-atlas/R12.md)、[R30 全篇](figure-atlas/R30.md) 与 [R14 图 2](figure-atlas/R14.md)。建议先定三个不同的问题。

| 哪个问题 | 草图与对照 | 图注和正文分工 |
|---|---|---|
| 参数为什么值得改变 | 左边剖面与位置，右边同一控制变量下的灵敏度。下一图并列阈值、漏电、离散等约束，标共同工艺点和失效区 | 图注说清仿真、制备、显微或电学实测各占哪格。正文说清选点依据和牺牲了哪一项 |
| 实测优势是否只是参考点平移 | 同一工艺线、尺寸与温度，(a) 对照参数位移，(b) 在匹配过驱动下比较，(c) 保留完整曲线，(d) 改为实际供电，注明未能达到的条件 | 图注声明阈值定义、漏压、几何、样本与归一化。正文先读 b，再读 d，分别报分母。只有匹配对象存在时使用这套控制 |
| 应用收益是否值得付代价 | 左边找共同速度或负载，右边以堆叠分量和总值给出功耗，保留静态代价、变异和不工作区 | 说明电路证据是仿真、后仿或芯片实测。正文分开器件层观察和下游预测。若没有电路验证，就在器件层给可用范围 |

> **图注示范**　Measured device characteristics at [temperature] for [process splits]. (a) [Extracted parameter] versus geometry. (b) Current at matched overdrive. (c) Full transfer curves for [selected geometry]. (d) Drive current at [supply] with [drain bias and normalization].

> **正文示范**　At matched overdrive, [device] delivers [value] relative to [control] [Fig. X(b)]. At [supply], the difference changes to [value] [Fig. X(d)]. We therefore evaluated whether the additional drive permits [a specified design choice] at fixed [speed or load].

工艺形貌、仿真电学、同线实测、片间统计和电路收益要标明各自证据。尺寸尚未制造时，用“预测的候选点”。若工艺与器件设计同时变，降低归因强度，在图注列出各组差异。

<a id="mechanism"></a>

## D　机理研究与新观察　何时不需要胜负图

若稿件的价值是解释异常，把现行解释作为参照。先画基本趋势，标出两种解释不再给出相同预测的范围。第二幅控制偏压、方向或温度，第三幅配另一种观测。最后把同一组物理参数拿回原始现象，标出仍未解释的区域。

- [R24 图 8、10–12](figure-atlas/R24.md) 用两个偏置方向的温度响应检验限制来源。实测总量、拟合项、由总量反推的分量和模拟场分布分别命名。
- [R32 图 3、4](figure-atlas/R32.md) 让宏观回线与显微图按事件相接，再换一个外场。重复使用同一条轨迹要在图注标清。
- [R33 图 2–4](figure-atlas/R33.md) 先定位异常，转向角度依赖，再讨论计算机制。坐标只部分重叠时，只在交集讨论直接差异。

写作时给出“旧解释预测什么 → 在哪一格出现什么分歧 → 另一种观测支持哪种解释 → 哪个量仍需验证”。这类论文的优势是能分辨此前混在一起的效应。没有共同工程指标时，可让机制解释收尾。

**图注示范**　Predicted and measured [observable] under [controlled condition]. (a) Both models were calibrated over [common range]. (b) The models predict opposite trends as [variable] increases beyond [value]. (c) Independent [measurement] under the same perturbation.〔只有确有反向趋势和独立观测时才采用后两项。〕

**正文示范**　Both descriptions reproduce [observation] in [range]. They diverge when [condition changes]. The measured [observable] shifts toward [direction], as predicted by [mechanism]. An independent [measurement] shows [finding], which constrains the contribution of [alternative].

若两种解释仍能给出相同观测，结尾改用 *The observed shift is consistent with [mechanism]. Distinguishing it from [alternative] requires [specific discriminator].* 此时结构图只负责提出可检验的物理关系。

<a id="transfer"></a>

## E　换研究方向时先找等价的比较问题

| 论文问题 | 应优先匹配什么 | 决定性图 → 旁证 → 表格 | 写作落点 |
|---|---|---|---|
| 新测量方法或数据集是否扩展可观测区 | 同样品、重叠量程、校准标准、分辨率和重复测量 | 重叠区与参考的差值 → 新范围内重复与检出限 → 范围、不确定度及缺测表 | 先证明重叠区可信，再写多测到什么。低于下限不能写成物理零值 |
| 控制策略是否更快恢复 | 相同初态、扰动、负载、采样、饱和上限与容差带 | 输入与输出共享时轴 → 首次进入并持续保持容差的时刻 → 超调、能量和失稳次数 | 速度和稳定性分开。先触线、随后越限时不能把首次触线写成稳定时间 |
| 电路或系统是否在有用工况下节能 | 相同工作量、质量、吞吐、温度、外围开销和证据层级 | 能量对吞吐 → 共同吞吐处的功耗分解 → 频率范围、面积及负载 | 理论上限、综合估计、后仿和实测分别命名。单元收益向系统外推要补系统数据 |
| 计算方法或学习模型是否能推广 | 同输入、训练信息、搜索预算和测试划分，按相关对象分组 | 同预算质量曲线 → 未见组配对差与失败 → 训练成本和分组样本表 | 分开任务内插值、跨条件外推和独立数据验证。验证集选出的最佳版本需另有测试依据 |
| 工艺窗口、配方或参数优化能否用于生产选择 | 相同约束、采样密度、工艺角和测量方式 | 可行域叠图 → 同约束点的代价 → 实测复核与失效端点表 | 离散可行点和连续窗口有不同证据要求。没有统计分布不能从面积推出良率 |

遇到新方向先替换“对象、可用输入、固定约束、独立单位、失效条件、最终决策”这六项，再选与 A 到 E 最接近的图序。若是综述，按方法边界、文献筛选与证据层级组织比较，保留报告缺口，避免把异质论文平均成统一效果。

<a id="partial-coverage"></a>

### 控制案例　只有稳定时间和部分超调记录时，怎样画出限时达标的优势

以下是构造的教学问题。两种控制器在相同初态、扰动、采样和执行器约束下接受 8 个负载台阶。稳定时间定义为温度第一次进入设定点 ±0.2 K 且此后直到 60 s 观察结束始终留在带内的时刻。到截止仍未稳定记为超时。没有波形时用记录表，不凭时刻补画温度曲线。

| 主图 | 画什么 | 一眼能核对的结果 |
|---|---|---|
| a　先看台阶 4–7 | 横向为台阶，纵向为控制器，格内写稳定时间。A 依次为 10、12、20、50、超时、超时、超时、缺测，B 为 9、11、25、超时、32、42、45、35 s。超时用斜纹，第 8 列分隔并保留 B 的已知值 | [按四格计数](#coverage)，双方达标 3，新增 3，丢失 1，均未达标 0。配对达标率由 4/7 到 6/7，增加 28.6 个百分点。第 8 项不进此分母 |
| b　再看速度 | 只在台阶 1–3 画 B − A 的稳定时间差，标零线，保留台阶顺序 | −1、−1、+5 s。只凭达标更多不能断言恢复普遍更快 |
| c　付出什么代价 | 同一横轴画最大超调的配对点。A 为 0.4、0.4、0.6 K，B 为 0.6、0.7、0.8 K。其余台阶未取得此项记录 | 有记录的 3 项超调均增加。最值得补的是台阶 4–7 的实测轨迹及超调，查新增和丢失达标的原因 |

**表注示范**　Eight steps were scheduled. Both outcomes were known for seven steps, including timeouts. Step 8 reached the target in 35 s with B, while the measurement for A was missing. Paired settling times and peak overshoots were available for steps 1–3.

**结果句示范**　Controller B settled within 60 s on six of the seven steps with paired outcomes, compared with four for A. It settled on steps 5–7, where A timed out, and missed step 4, where A settled in 50 s. Peak overshoot increased by 0.2–0.3 K on the three steps with measurements for both controllers.

如果需要讨论全部 8 项，在不猜测 A 第 8 项的前提下分别考虑它达标与未达标两种可能。B 在 8 项中达标 7 项，A 为 4 或 5 项，净增范围为 2–3 项。这是缺失结果造成的可能范围，不能当作置信区间。通用计算和逐项核对见[成图脚本](figure-production.md)。

## 将图序压缩到本次版面

先试着只保留**决定主张的面板、使比较公平的条件、最强反例或代价**。如果这些仍不能让读者理解改变的位置，补一个小结构图。若需要长文，就在每次跨度最大的地方展开验证，例如器件到电路、代表样本到总体、过程量到系统决策、预测到实测。图数由读者仍需判断的事情决定，最后按投稿要求实排。
