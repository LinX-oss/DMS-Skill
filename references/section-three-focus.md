# 第三部分重点对读　先让图承担一个明确的比较

[写作判断与起句](section-three.md) · [期刊逐段](section-three-journals.md) · [会议逐段](section-three-conferences.md) · [Chang He 等六篇，154 句](sentence-three-he.md) · [另九篇通讯样本，301 句](sentence-three-kou.md) · [两节对读目录](<../assets/library.html#open/课题组论文分类.html>)

沿用 Xufeng Kou 作为导师样本的工作假设。39 篇都有其署名。重点读明列通讯姓名的 11 篇、明列通讯邮箱的 R17 和 R30，以及 Chang He 署名的 6 篇。R05、R09、R12、R24 同时落在两组。R12 和 R35 的 Chang He 排首位，原文另有共同贡献说明。逐句观察反映这些合著论文的行文，个人偏好以用户转述和导师实际批注为准。

编号链接定位本节开始页。下文 P 为本节段号，S 为段内句序。具体每句的定位、英语句法提示和解读在上方两册。段落的引图与建议配读分列于期刊篇和会议篇。

| 本节原页 | 文章 | 段 / 句 | 先带着这个问题读 |
|---|---|---|---|
| [R12 EDL](<../assets/library.html#page=2/Sub-0.2 V-VTH Cryo-CMOS Technology via Halo Implantation and Metal-Gate Engineering.pdf>) | 低阈值工艺 | 2 / 7 | 工艺后怎样同时回答阈值、代价与可用供电 |
| [R35 MWSCAS](<../assets/library.html#page=2/Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling.pdf>) | 物理引导解耦网络提参 | 9 / 50 | 整体网络在哪里停住，哪些验证独立于训练曲线 |
| [R05 TCAS-II](<../assets/library.html#page=3/Cryogenic Model-Guided All-CMOS Voltage Reference and LDO for 30-298 K Operation With a 34.5 ppm-K Temperature Coefficient.pdf>) | 低温基准源与稳压器 | 6 / 35 | 启用修调、码间残差与后仿证据怎样分开 |
| [R09 JEDS](<../assets/library.html#page=8/Generic Cryogenic CMOS Device Modeling and EDA-Compatible Platform for Reliable Cryogenic IC Design.pdf>) | 统计模型与 PDK | 3 / 13 | 同一个模型实际改变了哪个设计决定 |
| [R10 ISCAS](<../assets/library.html#page=2/Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing.pdf>) | 低温 VLSI 流程 | 7 / 28 | 单器件差异怎样落到库级结果 |
| [R24 JQE](<../assets/library.html#page=2/Cryogenic to Room-Temperature Characterization of Modified Uni-Traveling-Carrier Photodiodes.pdf>) | 跨温区光电二极管 | 6 / 21 | 在正式横比前先约定判据 |
| [R04 JEDS](<../assets/library.html#page=2/Cryogenic CMOS RF Device Modeling for Scalable Quantum Computer Design.pdf>) | 射频器件建模 | 14 / 43 | 分项修正后怎样验证整组响应 |
| [R13 EDL](<../assets/library.html#page=2/Temperature-Driven Gate Geometry Effects in Nanoscale Cryogenic MOSFETs.pdf>) | 低温栅几何效应 | 5 / 17 | 用同一机制解释方向相反的两种修正 |
| [R14 EDL](<../assets/library.html#page=2/12-in Bottom-Pinned VCMA-MRAM Devices With 0.6 ns Switching Speed- 30 fJ-bit Write Energy- and 1014 Endurance.pdf>) | 底钉扎 VCMA-MRAM | 4 / 30 | 如何把最佳值、离散度及可靠性放在同一节 |
| [R15 JSSC](<../assets/library.html#page=3/A -251.4-dB FoM Calibration-Free Fractional-N Cascaded PLL With Wideband Oversampling Noise-and-Spur Cancellation.pdf>) | 免校准级联锁相环 | 12 / 59 | 理想预测怎样降到真实容差 |
| [R17 MWSCAS](<../assets/library.html#page=2/A 1.08 mW 0.1 MHz-2.5 GHz Wideband Cryogenic SiGe LNA With 1.54-6 K Noise Temperature for SNSPD Readout.pdf>) | 低温宽带放大器 | 4 / 18 | 同一张原理图怎样支撑四段 |
| [R22 TCAS-II](<../assets/library.html#page=2/A Read Margin Enhancement Circuit With Dynamic Bias Optimization for MRAM.pdf>) | MRAM 动态偏置 | 5 / 27 | 从静态最佳点到动态控制时序 |
| [R30 CSTIC](<../assets/library.html#page=2/FinFet Source-Drain Parasitic Resistance Optimization by TCAD Simulation.pdf>) | FinFET 寄生电阻优化 | 5 / 32 | 同漏电下怎样讨论工艺窗口 |
| [R32 TMAG](<../assets/library.html#page=2/Imaging Magnetization Switching Induced by Spin-Orbit Torque in Perpendicularly Magnetized Ta-CoFeB Structure.pdf>) | 磁化翻转成像 | 5 / 32 | 联合观察比单一读数多看到了什么 |
| [R33 TMAG](<../assets/library.html#page=2/Interfacial Resonance States-Induced Negative Tunneling Magneto-Resistance in Orthogonally Magnetized CoFeB-MgO-CoFeB.pdf>) | 负隧穿磁阻 | 6 / 43 | 两个独立信号是否在同一偏置发生变化 |

## 首先对读 R12 和 R35

### R12 · EDL　把读者最会质疑的代价放在收益旁边

**第二节末段 → 第三节 P1。** 提低温驱动需要低阈值，读者会追问关断。下一节 S1 先给双极性和长宽覆盖，S2 写 Y 函数为什么能减少自热对提取的干扰。此时 S3 的低阈值才是一个有测量依据的结论。S4 接着检查漏电，不把质疑推到讨论末尾。

| 读图次序 | 句中动作 | 读者可以作出的判断 |
|---|---|---|
| Fig. 3a，P1 S3 | 图号作引导，主语是两种极性的器件。先给上界，再给温区。 | 多种几何下，目标是否持续成立？ |
| Fig. 3b，P1 S4 | 图作主语，先读零偏电流的变化，再讨论温度规律。 | 追求低阈值时，关断行为怎样变化？ |
| Fig. 3c，P2 S1 | while 从句放不利因素，主句给相竞争的机制，括号图号接在净变化之后。 | 即使更早进入速度饱和，净驱动怎样变化？ |
| Fig. 3d，P2 S2–3 | 斜率变化引出过驱动需求，最后才写电源能否满足目标。 | 原文在 77 K 讨论 0.6 V 与 10⁷ 开关比的关系。 |

**具体核查。** PDF 第 2 页 Fig. 3b 图注把六个数量级的降幅写在 77 K，正文 P1 S4 写从 298 K 到 10 K。仿写只学把收益与风险放在一起。引用该数需先核对原始条件。3d 的纵轴是 ΔV，正文另给供电判断，轴值不可直接当作 VDD。已发表工艺的横比始于下一节 Fig. 4，同片不同器件选项的比较见 Fig. 5。这里同时出现了温度参照、功能门槛和技术对照，三种句子的谓语应当不同。

### R35 · MWSCAS　把整体方法的困难变成新结构的阅读顺序

**第二节末段 → 第三节 P1–P3。** 第二节把测试阵列交到 I–V 库。第三节第一句先讲常规提参的任务，第二句承认仍需这些物理约束，随后引出自动化。P2 清理默认温度项。P3 用 Fig. 3 解释四组特征，组名与后面验证对象相互对应。

**P4 是学习怎样提出改动的核心段。** 读 Fig. 4 时上下对照，横向读每种方案的输入、网络、输出和 MAE。按这个次序能复原九句话。

| 句序 | 写法 | 换到其他研究时应保留的细节 |
|---|---|---|
| S1–2 | 先说映射难在哪里，随后给已有整体网络扩大到 2000 个神经元、1000 轮仍有误差的例子，句末并列 Fig. 4a 与引文。 | 写清基线实际尝试过什么，区分文献报告与自己复现。 |
| S3–4 | This degradation 接住现象，说明作者如何解释，再以 To overcome this limitation 引出拆分以及 Fig. 4b。 | 先给理由再提出方法。若未测梯度或做消融，将冲突写作机制解释。 |
| S5–8 | 按输入、输出物理关联细化。体偏阈值差举出一个读者可重建的例子，再交代标签如何分配。 | 抽象名词后马上给一组实际变量，图和正文共用命名。 |
| S9 | 用分组回扣开头的收敛困难。 | 区分预期作用与已经验证的收益。 |

**P5 到 P9 每段换一个验收对象。** P5 用具体拓扑和损失说明如何训练。P6 用 Fig. 5 检查代表器件的多偏置 I–V，再另报样本总体误差。P7 用局部、全局的同序数字对照测量和模拟，配读 Fig. 6 的两组分布。P8 用 Fig. 7 区分阈值绝对误差和电流相对误差。P9 用 Fig. 8 把频率预测与工艺角分开。

**重画时值得改的地方。** Fig. 4a 和 4b 的横轴都是训练轮数，终点分别为 1000 和 200，曲线又是整体与分组两种误差。正文提到 50 轮后低于一项阈值。复用时用一致的尺度或并列标出不同范围，先核对误差聚合方式。证明“更快”需要同一目标、同一平台的耗时或相同预算的精度。仅从横轴终点相除得不到加速比。

## 再看另四篇 Chang He 署名论文

**R05 · TCAS-II。** P2 S2 的 0.5 V 是目标。S3 指出接近目标时仍可有大温漂，S4 回到第二节的 4 位修调，把未修调与修调后放在同一温轴。P2 S5–7 用相同句序复写另一输出，S8–12 补原因、150 K 比较点、分段代价和低温偏离。P3 对一颗样片按码看残差。Fig. 8(a) 为 77 K 实测功耗分解，(b) 是两种启动方案的后仿，(c) 是本方案负载阶跃后仿。换面板时重报证据来源。

**R09 · JEDS。** 第二节证明模型与测量相符。P1 沿 SRAM 设计决策进入 Fig. 18，速度和功耗说明电路表现，静态电流吻合回答模型问题。P2 S2–3 把阈值变化、过驱动不足、放电电流和停滞串起来。P3 让 Fig. 19b 的新通路正好对应 Fig. 19a 的失效节点，再到 c 看波形。学习时把问题波形和修复波形的输入、温度、来源写在图旁。

**R10 · ISCAS。** P2–5 每段用行内题先给动作，段内从器件图读规律，说明哪条库规则随之改变。P6 以 DFF 合并四项选择，P7 从一个单元扩到 17 种门。Fig. 6 给集合、均值和高收益门。这里比较的是 77 K 优化 ULVT 与 298 K LVT。若新稿主张某一版图改动单独有效，还需同温、同器件选项下的基线。

**R24 · JQE。** P2 S2–4 先定义理想功率，再规定最低光电流的零点和相对峰值下降 1 dB 的饱和判据。P3–4 给两种竞争机制，P5 汇总室温工作点，P6 说明电流扫到哪里。这个第三节的价值在于建立可以复核的室温基准。低温差异在第四节回答。

## 通讯样本怎样处理另外五类难题

| 对读位置 | 看哪两处证据 | 可迁移的写法 |
|---|---|---|
| R13 P1–5 与 R04 P3、P6、P13–14 | R13 先回读 Fig. 2，再用 Fig. 3 的相反修正解释尺寸分组。R04 从内核的跨导转向截止频率和 S 参数。 | 短文保留最有区分力的两组曲线。长文在每次增加模型自由度后找一个外部可观测量。 |
| R14 P2–4 与 R30 P1–5 | R14 最优切换点后仍报外场和离散度。R30 的 Figs. 3–5 用 a 给局部分量，用 b 给综合取舍。 | 把峰值放在获得它的条件旁。工艺窗口至少说明约束、目标及明显代价。 |
| R15 P5–7、P9–12 | 理想匹配仿真后故意改变增益、电阻和时延。Fig. 7 解释深度，Figs. 9–11 界定容差，Table I 汇总。 | 明列理想条件，单独给可实现限制。将何时仍能达标写成设计条件。 |
| R17 P1–4 与 R22 P1–5 | 前者沿 Fig. 3 读不同支路，后者由 Fig. 5a 切到 5b 再回 Fig. 2b 的极值。 | 一图多段时换观察位置。同一信号在结构图、时序图和正文始终同名。 |
| R32 P3 S7–9 与 R33 P4 S9 | 电阻暗示 +6 mA 已充分翻转，空间图像到 +7 mA 才均匀。另一篇在 3 nm 器件上将两种信号都对齐至 −600 mV。 | 两路观测出现分歧时说明新增分辨能力，同时变化时说明共同机制的证据。 |

## 按句改稿

本组 93 段共 455 个句子单元，段长中位数为 4 句。按正文显式出现 Fig.、Figs. 或 Figure 加数字计，73 段共 136 句提到图号，其中 24 句是段首句，只有 R05 P5 直接以图号起笔。全部 455 句中 11 句直接以图号起笔，35 句出现独立词 we。计算忽略图注、表号与小标题，跨页句只计一次。数值用于选择读法，不设句数、语态或引图频率指标。

以下英文是根据范文论证动作重新写的教学例句，方括号待换。动词随证据强度选择。

| 写作意图 | 英文示范 | 为什么这样排 |
|---|---|---|
| 引出面板的读法 | Figure [x] compares [A] and [B] at the same [bias] and [temperature]. | 读者先要知道谁与谁比，图作主语。下句必须说读出了什么。 |
| 直接强调结果 | At [T], [metric] decreased from [a] to [b] when [feature] was enabled (Fig. [x]). | 条件先落定，量作主语，数字相邻，图号在句尾提供核验位置。 |
| 避免把达标写成胜出 | At [V], both devices met the [target] over [range]. | 用 met 明确这是功能阈值。 |
| 把局限变成下一段 | The mean error fell to [value], while the largest deviation remained at [condition]. | 下一段从该条件切入，检查误差分布，紧跟 R05 的读法。 |
| 将结构解释和因果证据分开 | The reduction is consistent with [mechanism]. To isolate its contribution, we held [variables] fixed and varied [one factor]. | 第一句说明观察怎样支持解释，第二句只在做过相应对照时使用。 |

### 一段完整的写法练习

以下用 R05 P2 的已发表数据作示范，句子重新组织。数值只属于这篇论文。

> The measured reference voltage remained close to 0.5 V over 30–298 K (Fig. 5a). The untrimmed reference still exhibited a temperature coefficient of 109.58 ppm/K. With the 4-bit trimming network described in Section II enabled, the coefficient fell to 55.58 ppm/K, a reduction of 49.3%. Trimming adjusts the relative weights of the two temperature-dependent contributions in Eq. (4). Below 77 K, the reference voltage continued to decrease.

第一句给读者直观看到的电平，第二句换成真正要改善的斜率，第三句将改动、参照和收益放在一起，第四句回到前节机制，最后保留剩余偏差。正式写作还需在相邻位置交代 150 K 调节点与分段操作。练习时更换本稿对象，先找出哪两句话能由图直接读出，哪些需要方法或额外证据。
