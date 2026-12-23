# 引言后首节逐句对读　另九篇通讯样本

[句法与仿写](sentence-style.md) · [图文重点](section-two-focus.md) · [期刊段落](section-two-journals.md) · [会议段落](section-two-conferences.md) · [Chang He 六篇](sentence-cases-he.md)

按论文、段落和句子在段内的顺序读。第一列定位句子开始的页栏，第二列为句首片段，合并断词、上下标和行间空格。第三列用英文压缩重述句子骨架，便于看出主语和动词，有时改用主动语态。原文时态、从句、数值一律回 PDF 核查。公式引导语连同公式及 where 的说明一起算，分号连接的分句不拆。R10 P4 首句按印刷标点合读，宜将金属电阻一句另起。

## R04　JEDS · 2022　射频器件建模

[II. Experiment](<../assets/library.html#open/Cryogenic CMOS RF Device Modeling for Scalable Quantum Computer Design.pdf>)

### P1 · p2左→右

写晶圆与低温平台，从 100 kHz C–V 定工艺初值，区分近似不变的氧化层参数与漂移的阈值。再给 36 个多指管的尺寸覆盖、直流和射频原始数据，落到同一几何的温变。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | The experiments discussed in this work | experiments used an RF wafer | 样品、节点和仪器同句交代，读者先知道测的是什么。 |
| S2 · p2左 | Following the standard CMOS modeling | we measure C–V | 用惯例和频率定位初始步骤，再说明服务的模型参数，句尾给 Fig. 1。 |
| S3 · p2左 | It is found that the extracted | the parameters remain constant | 先报不变量，再用曲线横移指出在变的阈值。 |
| S4 · p2左 | Afterwards, temperature-dependent DC and S-parameter | we measure DC and RF responses | 由基础电容换到多尺寸样品，同句挂 Fig. 2a 的样本与 2b–e 的原始量。 |
| S5 · p2左 | From one set of the data | one geometry illustrates the trend | 限定示例尺寸、极性与两端温度，Fig. 3a 后列并行趋势。 |

### P2 · p2右

说明逐温校准和去嵌，固定偏置比较前向传输、输出及输入反射，末句交给建模。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | In the meantime, after excluding | calibration precedes the comparison | 先排除系统寄生，再给偏置和 Fig. 3b，条件多时可独立成句。 |
| S2 · p2右 | In accordance with the temperature-dependent | S21 increases | 把前一段的跨导趋势带到前向传输，明确参照温度。 |
| S3 · p2右 | In contrast, the S22 curves | S22 varies less | 只换一个参数，在相同条件下给对比。 |
| S4 · p2右 | Likewise, the reflection coefficient S11 | S11 stays nearly constant | 补输入端观察，再交代它对匹配设计的意义。 |
| S5 · p2右 | From the aforementioned DC/RF characterizations | the measurements form a database | 用直流与射频合称，把数据交给下一节提取和建模。 |


## R13　EDL · 2020　低温栅几何效应

[II. Experiment](<../assets/library.html#open/Temperature-Driven Gate Geometry Effects in Nanoscale Cryogenic MOSFETs.pdf>)

### P1 · p1右

把已有单器件研究与跨尺寸模型目标对照，给出 40 nm、两种极性和宽长范围，再选最小尺寸展示降温后的开关趋势。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p1右 | While previous efforts focused more | previous work focused on individual devices | While 从句给前人的范围，主句给本次规模、尺寸、Fig. 1a 和目的。 |
| S2 · p1右 | Figs. 1b and 1c present | Figs. 1b and 1c present typical curves | 从覆盖范围缩小到具名器件，明确它为何可作示例。 |
| S3 · p1右 | The switching behavior of both devices | switching improves on cooling | 先概括、再并列三项可读特性，温区放在末尾。 |

### P2 · p1右→2左

说明由转移曲线依次提取摆幅、阈值和导通电流。从公认的摆幅关系写到深低温下 n 因子偏离及尺寸差别。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p1右 | From the ID-VGS data in Fig. 1 | the curves yield three quantities | From 直接写数据来源，列出后续讨论顺序。 |
| S2 · p1右 | Fig. 2 summarizes the temperature-dependent | Fig. 2 summarizes the trends | 新图接住刚定义的量和尺寸条件。 |
| S3 · p1右 | Similar to other reports [17] | the swing follows a known relation | 先和前人的共性对齐，公式就地解释符号并给出低温端。 |
| S4 · p2左 | Besides, the semi-logarithmic n −T | the plots reveal an increase | 补充换成另一纵轴才清楚的现象，机理保留推测语气。 |

### P3 · p2左→右

转向关键几何效应。阈值漂移对长、窄器件更强，归一化电流主要按沟道长度分组，再用另一极性核验。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Strikingly, the gate geometry effect | geometry matters for two quantities | 先给本段判断并点名阈值和导通电流，后文分两支。 |
| S2 · p2左 | In particular, owning to the Fermi | the threshold increases | 先交代已知温度机制，回扣 Fig. 1。 |
| S3 · p2左 | Besides, it is seen that the temperature-induced | the shift grows for long narrow devices | 让漂移量作主语，明确哪两个方向加强效应。 |
| S4 · p2右 | On the other hand, the temperature-dependent | normalized current falls into two groups | 解释归一化消去了什么，再给分组依据。 |
| S5 · p2右 | Its evolution trend, however, is almost | the trend barely depends on width | 单句保留负结果，帮助排除一个不必要的模型自由度。 |
| S6 · p2右 | Furthermore, we need to point | PMOS data confirm the trend | 换极性复核，Fig. 2d/f 后直接落到为什么下一节需要几何项。 |


## R14　EDL · 2026　底钉扎 VCMA-MRAM

[II. Electrical Characterizations of VCMA-MRAM Devices](<../assets/library.html#open/12-in Bottom-Pinned VCMA-MRAM Devices With 0.6 ns Switching Speed- 30 fJ-bit Write Energy- and 1014 Endurance.pdf>)

### P1 · p1右→2左

并列传统顶钉扎与底钉扎层序。逐项交代缓冲层、SAF、自由层位置各想解决什么，随后压缩光刻、刻蚀和互连。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p1右 | To realize high-quality VC-MTJ devices | the team deposits a bottom-pinned stack | 用目标短语引出晶圆尺寸、工艺和层序。 |
| S2 · p1右 | Unlike the conventional top-pinned design | the new stack adds a buffer | 明确旧结构和出处，再讲新增层的位置与作用。 |
| S3 · p2左 | In addition, in the bottom-pinned | the stack protects the SAF | 从空间关系走到退火环节的保护条件。 |
| S4 · p2左 | This structure suppresses elemental intermixing | the structure limits intermixing | This structure 回指刚列的界面，接材料后果和文献。 |
| S5 · p2左 | Furthermore, the SAF layer is optimized | additional repeats strengthen compensation | 动作、物理变化、杂散场和对称开关依次连接。 |
| S6 · p2左 | Moreover, placing the free layer | moving the free layer mitigates shorts | 用动作作主语，点出具体失效模式及预期可靠性收益。 |
| S7 · p2左 | After thin film growth, the MTJ | patterning follows deposition | 按工艺顺序压缩常规步骤，Fig. 1a 放在步骤末。 |
| S8 · p2左 | Fig. 1b-c show optical microscopic | optical images show the array | 用 Fig. 1b/c 从叙述流程切换到已制成实物。 |
| S9 · p2左 | The cross-sectional TEM image (Fig | TEM confirms the geometry | 图号插入证据名后，报告尺度和侧壁，避免赋予照片电学结论。 |

### P2 · p2左→右

给全晶圆 562 个器件的磁滞、杂散场、TMR 与两态电阻分布，逐一接到对称性和读出。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | To evaluate the performance of the VC-MTJ | we measure 562 devices | 先给评价目标，再交代统计分母和覆盖范围。 |
| S2 · p2左 | Fig. 2a reveals that all | the loops show symmetry | Fig. 2a 开头，曲线形态与平均值一起支撑磁性判断。 |
| S3 · p2左 | Thanks to the high-quality SAF | the average stray field is lower | 本组数值、Fig. 2b 和文献参照值贴近出现。归因强度视对照而定。 |
| S4 · p2左 | Likewise, the uniform MTJ array | the distribution narrows | 一组给均值和变异系数，比较文献时两项顺序不变。 |
| S5 · p2右 | In addition, the resistance histograms | histograms quantify the two states | Fig. 2d 接两态电阻及离散，再翻译成判决裕量。 |
| S6 · p2右 | These results again manifest high | the results support stack quality | 用集合主语回收本段，再给综合器件量，不抢写后续耐久结果。 |


## R15　JSSC · 2026　免校准级联锁相环

[II. Phase-Domain Noise Cancellation Fundamentals](<../assets/library.html#open/A -251.4-dB FoM Calibration-Free Fractional-N Cascaded PLL With Wideband Oversampling Noise-and-Spur Cancellation.pdf>)

### P1 · p2左

从增益匹配要求指出既有前馈路径在鉴相非线性下的误差，预告旁路和过采样两层处理。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | The effectiveness of noise cancellation | cancellation requires gain matching | 把整个方法的成败压到一项可分析条件。 |
| S2 · p2左 | Previous V-FFNC techniques are able | previous paths introduce gain errors | 先承认已有匹配能力，再定位非线性误差和后果。 |
| S3 · p2左 | To overcome this limitation, in this section | we propose a bypass | 目的承接刚才的误差，主句直接写信号改从哪里取。 |
| S4 · p2左 | Besides, by showing the limitation | we add oversampling | 在总述中预告第二个独立困难和动作。 |

### P2 · p2左→右 A

在原级联环路上增加相位域抵消支路，逐节点解释分频、鉴相和增益补偿，说明免首级鉴相增益校准和带宽依据。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Based on a conventional second-stage | we add a cancellation path | 先锁定沿用的两级结构，再把自己的改动指向 Fig. 2 红框。 |
| S2 · p2右 | Specifically, given that the noise | the spectrum exhibits low-pass behavior | 给噪声来源与滤波条件，以频谱形态作推论。 |
| S3 · p2右 | After propagating through the frequency | division scales the noise power | 沿信号经过分频器，只更新变化的量。 |
| S4 · p2右 | Afterward, the extracted noise and spurs | the path compensates the gain | 写前馈、增益补偿和相加位置，句尾回到抵消目标。 |
| S5 · p2右 | Here, it is worth mentioning | the path avoids gain calibration | 先给节省的步骤，再解释复用哪一鉴相器导致它。 |
| S6 · p2右 | More importantly, benefiting from its independence | the bypass relaxes the bandwidth limit | 点明绕过了哪种限制，用既有路线作比较。 |
| S7 · p2右 | In addition, due to the direct | the tap can suppress additional noise | 按取样位置推导另一收益并指向 §III 验证。 |
| S8 · p2右 | In summary, the proposed P-NSC | the first design improves robustness | 总结第一版收益，为下一段暴露残余问题留空间。 |

### P3 · p2右→3左 B

指出分频下采样把高频噪声和杂散折回带内，限制第一版的抵消深度。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | When a frequency divider is used | division entails downsampling | 先写不可避免的操作。 |
| S2 · p2右 | However, this process, when performed | downsampling introduces aliasing | 把这一操作放回新路径，指出代价。 |
| S3 · p3左 | It translates intrinsic high-frequency noise | folding transfers noise into band | 用代词接住唯一对象，说明哪种量被移到哪里。 |
| S4 · p3左 | In this context, this noise | folding limits cancellation depth | 将现象收窄为具体性能限制。 |

### P4 · p3左→右 B

引入多相重定时、并行鉴相与合并，解释等效采样率、谱间距和增益，再交代异或鉴相及电阻求和。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | To address this issue, we | we refine the first path | 接住折叠问题，动词表明在第一版上继续改进。 |
| S2 · p3左 | As illustrated in the red | retimers generate multiple phases | 指 Fig. 3 红框，给出实现过采样的器件和信号来源。 |
| S3 · p3左 | These oversampled outputs are then | the outputs are combined | 把前句产物移作主语，顺序写并行处理与输出汇合点。 |
| S4 · p3右 | Accordingly, unlike the single-phase downsampling | oversampling increases spectral spacing | 回到 Fig. 2 的旧路径，再指 Fig. 4 的频谱差别，解释为何减轻带内折叠。 |
| S5 · p3右 | Furthermore, due to the automatic | unit gain removes a discrepancy | 补另一层收益及其来源，避免只写采样率。 |
| S6 · p3右 | To this end, both PDC | the implementation uses matched detectors | 将理想操作改写成鉴相和电阻求和两种硬件动作。 |
| S7 · p3右 | Therefore, this lowcomplexity, op.amp-less digital | the path simplifies scaling | 以少用的模拟部件解释可扩展性。具体幅度留待验证。 |


## R17　MWSCAS · 2026　低温宽带放大器

[II. Cryogenic Device Characteristics and Modeling](<../assets/library.html#open/A 1.08 mW 0.1 MHz-2.5 GHz Wideband Cryogenic SiGe LNA With 1.54-6 K Noise Temperature for SNSPD Readout.pdf>)

### P1 · p1右→2左 A

沿信号链解释光子触发、电流重分配和窄脉冲，由幅值与前沿逐项推出带宽、增益、噪声、阻抗与冷量要求。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p1右 | As illustrated in Fig. 1 | the system consists of four stages | Fig. 1 前置，按信号流而非零件名称随意排序。 |
| S2 · p1右 | Here, the detector itself operates | the detector follows a transient process | 把总图第一块变成主语，给物理过程和等效量。 |
| S3 · p1右 | During operation, the nanowire is at first | the wire starts below the critical current | 先写事件前偏置，数字说明离触发条件多近。 |
| S4 · p1右 | Therefore, upon photon absorption, a localized | a photon creates a hotspot | 用触发事件标明改变发生的时刻。 |
| S5 · p1右 | In this context, the current | current redistributes | 由阻态变化推出电流去向，末尾把脉冲送到放大器。 |
| S6 · p1右 | It is noted that during | the pulse is weak and fast | 用时间常数和幅值把上句输出变成可设计的输入。 |
| S7 · p2左 | Consequently, the SNSPD front-end circuit | the front end must meet several constraints | 每个要求后给一个目的，分清目标和本稿已实现值。 |
| S8 · p2左 | Furthermore, a stable 50 Ωinput-impedance | input matching preserves fidelity | 补上反射可能引发的失真，避免只强调增益。 |

### P2 · p2左→右 B

说明常规模型温区有限。比较 300 K 和 4 K SiGe HBT 输出曲线、拐点和相同电流条件下的跨导预期，推到低电流偏置。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Considering that commercial process design | the PDK has a limited range | 先给商用验证边界，再提出器件模型要求。 |
| S2 · p2左 | Accordingly, a set of SiGe | we characterize HBTs | 接着交代工艺、样本类型和测试条件。 |
| S3 · p2左 | Fig. 2 exemplifies a pair | Fig. 2 compares two temperatures | 图先定位横纵量，两温顺序清楚。 |
| S4 · p2左 | It is clear that the SiGe-HBT | the data limit extrapolation | 从实测温差推到直接外推的风险。 |
| S5 · p2左 | Quantitatively, compared to the room-temperature | collector current increases | 先交代相对室温，再给跨偏置的幅度范围。 |
| S6 · p2左 | Concurrently, the saturation-to-active transition in the low-VCE | the transition sharpens | 换读同图中低压区的形状及含义。 |
| S7 · p2左 | In particular, the device reaches | the device reaches a fixed fraction earlier | 固定峰值比例再比所需电压，把“更陡”变成可复核读数。 |
| S8 · p2左 | Given the relationship of IC(VCE | the current relation links gain to temperature | 公式与参数定义后才谈跨导和电流增益的方向。 |
| S9 · p2左 | For instance, the reduction of thermal | a fixed-current estimate predicts higher gm | 明确同电流及理论预期，避免混作直接测得倍数。 |
| S10 · p2左 | As a result, such salient | the trend supports lower bias | 由器件优势推到同增益下的偏置选择，最后回到低温系统热负载。 |

### P3 · p2右 B

在 HiCUM 中更新迁移率、饱和、非线性与寄生项，说明与实测的一致性，交给低噪声放大器设计。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | Based on the measured temperature-dependent | the measured data support a compact model | 承接上一段的测量，明确模型沿用的框架。 |
| S2 · p2右 | The model extraction process primarily | extraction updates selected terms | 先列温标和寄生，再讲非线性部分改动的目的。 |
| S3 · p2右 | Along with the calibrations of the R/L/C | the simulations agree with measurements | 以拟合和下游设计衔接。若准确度是主贡献，应补误差证据。 |


## R22　TCAS-II · 2024　MRAM 动态偏置

[II. Optimal Bias Voltage for Maximum Margin](<../assets/library.html#open/A Read Margin Enhancement Circuit With Dynamic Bias Optimization for MRAM.pdf>)

### P1 · p1右→2左

引用偏压相关 TMR 模型，定义零偏值和降至一半时的特征电压。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p1右 | In general, TMR ratio of an MRAM | TMR depends on bias | 一般关系和温度条件前置，式 (1) 后用 where 定义两个特征量。 |

### P2 · p2左

解释参考支路与单元同偏置，定义最小电流差，由两态平均电流得到对称读裕量。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | As illustrated in Fig. 1(b) | the cell and reference share a bias | 回指 Fig. 1b 的共同偏置，把两个电流送到判决端。 |
| S2 · p2左 | The sensing margin (IM) is defined | margin is defined as a minimum | 先写最坏情况下的定义，再用公式精确限定。 |
| S3 · p2左 | IREF is usually generated by the reference | the reference combines two states | 从目标量转到电路来源，Fig. 2a 紧跟对象。 |
| S4 · p2左 | Afterwards, the current is scaled | a mirror scales the current | 补出比例操作，平均值如何得到可沿图核查。 |
| S5 · p2左 | In this regard, the sensing | the two margins become equal | 从结构推结果，再把关系展开为式 (2)。 |

### P3 · p2左

指出裕量先升后降，过高偏压反而有害，令导数为零求峰值位置。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Accordingly, the read bias voltage | Fig. 2b shows margin versus bias | 用新面板把解析式换成可观察曲线。 |
| S2 · p2左 | Instead of an monotonically increasing | the margin peaks and then decreases | 明确峰前峰后方向，直接回应偏压能否不断加大。 |
| S3 · p2左 | Mathematically, VOPT can be derived | a derivative gives the optimum | 把图上极值写成数学条件，式 (3) 让后面能讨论参数。 |

### P4 · p2左→右

分别改变两个参数，解释工艺和局部温度如何移动最佳点，归结为逐块实时跟踪的必要性。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Guided by (3), we can observe | the optimum varies | 先借式 (3) 给主结论，不急于报所有扫描。 |
| S2 · p2左 | Instead, VOPT is positively correlated | two parameters set the direction | 把“不固定”改写为随哪些量正向变化。 |
| S3 · p2左 | As summarized in Fig. 3(a) | varying TMR shifts the optimum | Fig. 3a 前置，给自变量起终值与响应幅度。 |
| S4 · p2左 | Concurrently, by appropriately adjusting the characteristic | varying the characteristic voltage shifts it | 平行句换另一个量，Fig. 3b 收尾。 |
| S5 · p2左 | It is noted that the fabrication | processing varies both quantities | 把受控扫描翻成实际阵列里会发生的情况。 |
| S6 · p2左 | Therefore, it is important to precisely | blocks need local tracking | 由空间差异得出第一项设计要求。 |
| S7 · p2左 | Moreover, both ambient thermal conditions | temperature also shifts the parameters | 补环境和自热，引入另一变化轴。 |
| S8 · p2左 | For instance, Fig. 4(a) shows | the temperature plots quantify the shift | Fig. 4a 给输入变化，4b 给同一例子的输出后果，注意前图数据来源。 |
| S9 · p2右 | Under such circumstances, real time | operation needs real-time tracking | 把空间和温度两条证据合成 §III 需要实现的动作。 |


## R30　CSTIC · 2023　FinFET 寄生电阻优化

[Method](<../assets/library.html#open/FinFet Source-Drain Parasitic Resistance Optimization by TCAD Simulation.pdf>)

### P1 · p1右

给 N 型 FinFET 的 TCAD 结构，把总电阻分到沟道及源漏，再把源漏分为间隔层下、外延区和接触。交代固定参考、积分求取和相减所得各项。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p1右 | In this paper, a N-type | the authors build a simulation deck | 开句给器件类型、工具和出处，标清模拟性质。 |
| S2 · p1右 | As shown in Figure 1 | Fig. 1 locates the resistance terms | 图先定位，两个等式拆解，再由 where 解释物理位置。 |
| S3 · p1右 | According to the measured data | measurements set a reference value | 给哪项固定、固定依据及数值，与下一句提取量分开。 |
| S4 · p1右 | Rch and Rspa can be determined | integration yields two components | 将直接能求的两项并列。 |
| S5 · p1右 | Hence, using Eqs.(1) and Eqs.(2) | the identities yield the remaining terms | Hence 加式号，指出哪些量来自回算。 |

### P2 · p1右→2左

以传统外推法为参照，核查积分法所得总寄生及各项随偏置的趋势。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p1右 | Historically, the parasitic S/D resistance | the conventional method extrapolates resistance | 先给传统参照的计算关系与引文。 |
| S2 · p1右 | As shown in Figure 2, the curve of Ron | Fig. 2 relates terms to bias | 原文此句主干不完整。新稿可让图作主语，明确纵量与横量。 |
| S3 · p2左 | Wherein, the device operates in the linear | the extrapolation estimates the intercept | 给线性区偏置、曲线和外推位置，宜独立成完整句。 |
| S4 · p2左 | There is little difference between | the estimates agree | 先说共同能得到的总量，结论仅到接近。 |
| S5 · p2左 | Furthermore, solely the channel component | the channel term tracks the total | 由总量深入到哪一项随偏置变化。 |
| S6 · p2左 | In contrast, the individual components | parasitic terms stay nearly constant | 同轴换主语，给其余各项的趋势。 |
| S7 · p2左 | The conductance integration method can not only extract the | integration separates the components | 把方法价值落在多出来的分量信息和它允许的下一步动作。 |

### P3 · p2左

从寄生占总电阻近半推进到间隔层下分量占比，选定后文优化对象。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | As shown in Figure 2(b) | parasitics account for nearly half | Fig. 2b 前置，总体占比给出优化必要性。 |
| S2 · p2左 | Specifically, Rspa constitutes a substantial | the spacer term warrants attention | 缩到关键分量，句末把它交给下节结构扫描。 |


## R32　TMAG · 2020　磁化翻转成像

[II. Experiment](<../assets/library.html#open/Imaging Magnetization Switching Induced by Spin-Orbit Torque in Perpendicularly Magnetized Ta-CoFeB Structure.pdf>)

### P1 · p2左

给层叠、退火和六端霍尔条尺寸，将材料和几何固定。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | The HM/magnetic material heterostructure studied | Fig. 1a identifies the stack | 先给样品与图号，读者建立空间参照。 |
| S2 · p2左 | The stacked-layer Ta/CoFeB/MgO was successively | the film is deposited and annealed | 按制备顺序给两步和退火目的，条件跟在动作旁。 |
| S3 · p2左 | After the sample growth, standard | patterning produces a Hall bar | 从薄膜过渡到可测器件，末尾给几何尺寸。 |

### P2 · p2左→右

沿电流、测压端和光斑解释同步采集。用矫顽场一致的两条回线和饱和图像定义灰黑、磁化正负及电阻符号。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | The SOT-induced magnetization switching dynamics | the microscope targets the central region | 写清测量对象、光斑和 Fig. 1b 红框，同一位置是后文配准依据。 |
| S2 · p2左 | During the experiment, after the longitudinal | two signals are recorded together | 先写激励方向，再并列电压端口和实时图像，将同步性放在句末。 |
| S3 · p2左 | Specifically, Fig. 1(c) and (d) | two panels summarize magnetic response | 用 Fig. 1c/d 把两类读数与同一温度对应。 |
| S4 · p2左 | The nearly square-shape magnetic hysteresis | both loops share a coercive field | 两通道给同一参照量，说明为何能互相校验。 |
| S5 · p2右 | Furthermore, the inset grayscale MOKE | gray levels identify the magnetic states | 从插图明暗接到磁化方向和电阻符号，建立后续读图规则。 |
| S6 · p2右 | Consequently, we are able to systematically | the setup resolves spatial and temporal changes | 把可执行的观察动作作为本段终点，下一段再给具体发现。 |


## R33　TMAG · 2024　负隧穿磁阻

[II. Experiment](<../assets/library.html#open/Interfacial Resonance States-Induced Negative Tunneling Magneto-Resistance in Orthogonally Magnetized CoFeB-MgO-CoFeB.pdf>)

### P1 · p2左

给正交磁化堆栈、自由层与固定层的厚度和方向，交代退火，再用截面和元素分布检查势垒晶体及界面。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | The orthogonally magnetized MTJs were | the junctions are grown on a substrate | 被测对象开头，生长平台与工艺跟后。 |
| S2 · p2左 | The MTJs featured a film | the stack contains specified layers | 层序与厚度集中写，Fig. 1a 紧接，对照变量保留符号。 |
| S3 · p2左 | The 1 nm-thick bottom CoFeB | the two magnetic layers serve different roles | 用并列结构将厚度、层位、磁化方向和功能锁定。 |
| S4 · p2左 | To ensure the high quality | annealing stabilizes the layers | 目的在前，温度时间与引文随操作给出。 |
| S5 · p2左 | The cross-sectional high-resolution transmission electron | the micrograph reveals the interface | 把证据本身换成主语，只报分辨得到的晶格与边界。 |
| S6 · p2左 | In addition, the colored EDX | mapping shows elemental distribution | Fig. 1b 给第二渠道，用可检测范围限定扩散判断。 |
