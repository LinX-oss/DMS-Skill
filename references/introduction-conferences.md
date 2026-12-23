# Introduction 逐段精读　14 个会议系列 · 21 篇

[通用写法](introduction.md) · [导师与 Chang He 重点对读](introduction-focus.md) · [期刊篇](introduction-journals.md) · [书目与指纹](corpus.md)

页码按本机 PDF 从 1 起算。点击题名回到原件。P 按首行缩进、段距和句法连续性划分自然段，跨栏、跨页或被图隔开的续句仍算同段。段内分几层意思在同一行写完。R02、R19、R23 用“导入”指没有 Introduction 标题的正文开头。R34 有独立引言标题。R18 依据页面图像读段。

第二列复述原文逻辑，第三列解释为什么接得上或如何改进。每篇末尾另指出可回查的图或章节。短语与文献号均只在原文语境内适用。篇幅、分段和出现过的性能用语都是范文观察。

ISCAS R03、R18、R10、R31　/　MWSCAS R17、R35　/　CICC R02、R19　/　IEDM R37、R29　/　INTERMAG R23、R28　/　EDTM R08　/　CSTIC R30　/　ICSICT R25　/　ISOCC R01　/　ICTA R11　/　PEAC R26　/　APCCAS R21　/　DRC R34　/　SIECPC R38

## ISCAS

R03、R18 从系统落到模块。R10、R31 同在 2026 年，一篇接通设计流程，一篇把不同层次的改动分开对应困难。

### R03　2022 · Yongqi Hu　低温 DAC

[Cryo-CMOS Model-Enabled 8-Bit Current Steering DAC Design for Quantum Computing](<../assets/library.html#open/Cryo-CMOS Model-Enabled 8-Bit Current Steering DAC Design for Quantum Computing.pdf>)

**用已有设计里两种互补的不足提出联合目标**　2 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 由量子信息处理过渡到深低温量子芯片和室温控制仪器。量子比特规模增加后，长线、热噪声和相干限制使布置方式难持续。 | 段末的限制来自两端距离，下一段首先改变距离。 |
| P2 · p1左→右 | 近端控制把数字电平与毫伏脉冲的转换交给 DAC。已有设计一类降温后差分非线性从 0.11 恶化到 0.64 LSB，另一类保住线性却超出制冷预算。本段最后给建模平台和集成电流参考的 8 位电流舵 DAC。 | 用两个不同的前例说明需兼顾线性与功耗。把模型放在 DAC 之前，读者知道设计依据为何先讲。 |

**回到证据。** Fig. 1 给系统接口，Figs. 2–5 是模型与设计，§IV 验证为仿真。前人测得的退化不能写成本文提升幅度。

### R18　2024 · Renhe Chen　异步 SAR ADC

[A 12-bit 75 MS/s Asynchronous SAR ADC with Gain-Boosting Dynamic Comparator](<../assets/library.html#open/A 12-bit 75 MS-s Asynchronous SAR ADC with Gain-Boosting Dynamic Comparator.pdf>)

**把整机性能拆到最需要改的一块**　3 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 由中高分辨率转换的应用写到 SAR 反馈环，点出比较器、电容 DAC 和逻辑，再解释缩放与混合架构为何沿用这套结构。 | 已在 Fig. 1 中给出模块位置，下一段可以准确聚焦比较器。 |
| P2 · p1左→右 | 中等位数下比较器主导噪声，高速下为满足噪声与速度又要多耗电。已有改进多面向低速，由此提出噪声、速度和功耗同时可接受的要求。 | 把“高能效”拆成三项需要配平的量。 |
| P3 · p1右 | 提出带增益增强动态比较器的异步 ADC。接着预告比较器原理、整机实现和流片测量。 | 先检验局部机制，再看整机是否受益，两个层次各有对照。 |

**回到证据。** 本篇文字层残缺，依 p1 页面读三段。Fig. 1 先定位比较器，Fig. 2 和 Table I 做等噪声或等功耗的局部比较，Figs. 7–9 与 Table II 再看 ADC 实测。

### R10　2026 · Yumeng Yuan　低温 VLSI 流程

[Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing](<../assets/library.html#open/Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing.pdf>)

**把器件层的潜力翻译成流程中缺失的两个环节**　3 段 · Chang He 署名

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 从集成电路需要持续提升性能写到传统缩放遇到功耗、漏电和复杂度问题，段末给出低温运行这条候选路径。 | 只在末句引入低温，下一段不必重开背景，只要检查低温价值能否兑现。 |
| P2 · p1左 | 把漏电、驱动和亚阈值摆幅的变化翻译成待机功耗、开关特性和延迟。已有研究显示应用潜力，走向大规模设计仍需可靠的低温 PDK 和针对低温优化的标准单元库。 | 前面讲器件会变好，末尾指出设计工具要用什么才能利用这种变化。两个交付物直接限定下一段。 |
| P3 · p1左→右 | 提出遵循 EDA 标准的流程。依次交代低阈值器件、门尺寸比例和布局优化，再报单元能延积和 32 位处理器的最大时钟与功耗。段末预告流程、单元、实现和结果。 | 让上一层的输出成为下一层的输入。先写库做了什么，再写用该库实现的处理器能做什么。跨温比较要保留参照温度。 |

**回到证据。** Fig. 1 看流程，Figs. 5–6 看单元，Fig. 8、Table I 看处理器后仿。引言中的单元能延积降幅 23%–34% 是范围，正文还有门级平均值。最高频率与固定时钟功耗分别验收。

### R31　2026 · Tianhao Chen　全并行 Ising 机

[Fully Parallel Ising Machine with MRAM based p-bit Probabilistic Simulated Annealing](<../assets/library.html#open/Fully Parallel Ising Machine with MRAM based p-bit Probabilistic Simulated Annealing.pdf>)

**让器件、算法和实现各自回答前面列出的一项限制**　4 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 将一组组合优化任务收束成寻找低能态的共同计算问题。 | 从问题类别转向现行求解硬件的成本。 |
| P2 · p1左 | 按共同瓶颈比较既有路线，指出外部随机源的实现开销、同步约束和停滞导致的长尾。 | 分开列出三种不足，避免后面用一个器件优点解释全部结果。 |
| P3 · p1左 | 引入概率器件的固有随机性，解释它能替代系统中的哪项功能。 | 器件特性解决一部分开销，还需说明怎样避免停滞和支持并行。 |
| P4 · p1左→右 | 提出并行架构，分别介绍处理停滞的机制和轻量处理单元，交代系统级预期收益。 | 从前文逐项收回问题，后文的速度、能耗与收敛评价分别对齐。 |

**回到证据。** Fig. 1 讲整体构想，Figs. 3–5 与 Table I 对照不同层次。收敛统计、电路模拟和实际芯片结果各有证据要求。

## MWSCAS

同届的 R17 和 R35 都先说明低温设计为何需要可信模型。前者用模型做电路，后者把获得模型本身当作贡献。

### R17　2026 · Yiyao Zhu　低温宽带放大器

[A 1.08 mW 0.1 MHz–2.5 GHz Wideband Cryogenic SiGe LNA With 1.54–6 K Noise Temperature for SNSPD Readout](<../assets/library.html#open/A 1.08 mW 0.1 MHz-2.5 GHz Wideband Cryogenic SiGe LNA With 1.54-6 K Noise Temperature for SNSPD Readout.pdf>)

**同一条低温模型证据，在这里用来支撑整机选择**　3 段 · 明列 Xufeng Kou 通讯邮箱

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 先给探测器脉冲幅度和上升时间，由弱而快的信号推出 4 K 近端放大需求。说明 CMOS 的噪声与跨导限制及 SiGe 候选优势，再指出缺可信模型使带宽、噪声与功耗难以协同优化。 | 连续回答为何靠近、为何选择这种器件、还差什么。最后的模型缺口服务于放大器指标。 |
| P2 · p1右 | 先点出工艺、功耗和低温放大器。把基于器件表征的模型放在中间，最后报频带、增益、噪声温度和亚毫伏脉冲读出。 | 开头的脉冲要求在本段收回。设计方法是依据，终点是读出。 |
| P3 · p1右 | 独立预告器件与拟合、电路实现、两温测量及结论。 | 读者可以分别追查模型根据和实物结果。 |

**回到证据。** Fig. 1 是读出链，Fig. 2 交代器件依据，Figs. 7–9 回到增益、噪声和探测器脉冲。真实读出是引言任务的终点。

### R35　2026 · Chang He　物理引导解耦网络提参

[Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling](<../assets/library.html#open/Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling.pdf>)

**两个不同的局限分别引出“需要新模型”和“需要新获得方式”**　2 段 · Chang He 署名

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 从控制电子学靠近量子芯片带来的延迟与噪声好处，推到低温紧凑模型需求。商业模型温区及未覆盖现象说明为何要补模型，传统实测与人工提参的设备和时间成本说明为何还需自动化。 | 末句把两件事合并成“以可承受的成本获得可信模型”。若只写第一层缺口，读者仍可问为何不手工重标。 |
| P2 · p1左→右 | 开头直接交付自动提参框架。沿 Fig. 1 从阵列测试、代表样本、失配分析走到标定，再说覆盖典型、统计与连续温度。章节预告接在本段尾，并跨栏续写。 | 把工作分成数据从哪里来、如何建模、怎样核验。下一节先讲测试阵列，网络结构的细节留给 §III。 |

**回到证据。** Fig. 1 给完整路径，Fig. 4 才具体比较网络，Figs. 5–8 验器件、统计、跨温和电路。引言提出降低提参负担的动机，未给端到端节时倍数。

## CICC

两份 PDF 都从题头直接进入正文。这里只分析首段承担的引入功能。以开始讲电路原理的下一段为分界，未把开头当作投稿摘要。

### R02　2025 · Xingyu Qi　深低温温度传感器

[A PMOS-Based Deep Cryogenic CMOS Temperature Sensor Achieving a Range from 10K to 410K with a Relative Inaccuracy of 0.5% (3σ)](<../assets/library.html#open/A PMOS-Based Deep Cryogenic CMOS Temperature Sensor Achieving a Range from 10K to 410K with a Relative Inaccuracy of 0.5- -3--.pdf>)

**在一段里从温度失效筛到具体感知量**　无独立节名，导入 1 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| 导入1 · p1左 | 由自热与过热风险提出片上测温，按深低温响应筛查双极器件、电阻和 MOS 路线。借已有观测说明 PMOS 阈值在两个温区的特征，交代机理解释仍有分歧、灵敏度受工艺影响，再用本工艺数据支持选择，末句报温区与误差。 | 段内推进依靠不断缩小的选择范围。允许机理未完全厘清，器件选择仍需本工艺实测。读者接着需要知道如何把阈值变成读数。 |

**回到证据。** PDF 没有独立 Introduction。题头后第一个连续段落止于量程和相对误差。下一段从 Fig. 2 感知原理开始。Fig. 1 同时承担场景、候选比较与选型依据。

### R19　2025 · Yongqi Hu　级联锁相环噪声与杂散抵消

[A Fractional-N Cascaded PLL Employing the Calibration-free Noise-and-Spur Cancellation Technique](<../assets/library.html#open/A Fractional-N Cascaded PLL Employing the Calibration-Free Noise-and-Spur Cancellation Technique.pdf>)

**同一段内比较两条路径，把前级矛盾交给新架构**　无独立节名，导入 1 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| 导入1 · p1左 | 先分清两级环路的职责，写前级环振面积小却带来噪声和杂散。扩大带宽受稳定性限制，前馈抵消又要校准。提出免校准过采样路径和第二级振荡器改动，给参考时钟条件下的抖动、功耗及综合指标。 | 先把两类代价说清，免校准与有效带宽才有意义。前级、振荡器及整机指标的主语应分别明确。 |

**回到证据。** PDF 未单列引言。开头至综合 FoM 为一个完整导入段，随后进入 Fig. 1 的路径说明。对读 R15 时只确认题目、引用与指标的关系。

## IEDM

R37 选择材料平台，R29 解决无需辅助磁场的器件操作。比较尺度由材料性质组合推进到器件工作条件。

### R37　2021 · Fenghua Xue　窄带半导体异质结

[Narrow-Band Semiconductor Heterostructures for Efficient Spintronic Memory Device Applications](<../assets/library.html#open/Narrow-Band Semiconductor Heterostructures for Efficient Spintronic Memory Device Applications.pdf>)

**依据所需特性组合引入新材料**　2 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 以电荷到自旋的转换效率切入存储器写入，交代重金属与拓扑绝缘体的既有能力，再引出半导体异质结可利用能带和界面工程实现电调控的机会。 | 现有材料已经有效，新材料的理由在于多项能力能否并存。 |
| P2 · p1左→右 | 提出晶格匹配的异质结，用 Table 1 概括迁移率、调控、兼容性等特性，再预告厚度相关测量与室温磁化切换验证。 | 先提出选择依据，后验证材料特性是否传递到实际器件动作。 |

**回到证据。** Fig. 1 和 Table 1 先比较途径与材料，Figs. 9–20 再分开验证物理量和开关。引言的写电流与摘要的力矩效率属于不同指标。

### R29　2024 · Puyang Huang　无场翻转 MRAM

[Field-Free Rashba-Type Crystal Torque MRAM with High Efficiency and Thermal Stability](<../assets/library.html#open/Field-Free Rashba-Type Crystal Torque MRAM with High Efficiency and Thermal Stability.pdf>)

**先确认替代技术解决了什么，再揭示它引入的新条件**　3 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 从已采用的 STT-MRAM 写入电流与速度问题，转向读写分离的 SOT 结构。 | 替代路线解决的是速度与架构问题，下一段追问使用它还需要什么。 |
| P2 · p1左 | 确定性切换通常需要辅助场。已报道的无场方案常增加层数或结构复杂度，引出利用晶体不对称性的自旋力矩，并说明为何可能兼顾效率与缩放。 | 从“无需外场”再收紧为“以较简单结构实现无场操作”。 |
| P3 · p1左→右 | 给出量子阱异质结构与磁隧道结的结合，分别提出结构、有效场和热稳定性收益，最后交代无场操作的温区和电流密度比较。 | 先交付器件，再把操作条件与优势绑定。下一节要先验证所依赖的物理量。 |

**回到证据。** p3 Table 1 比较无场方案的制造复杂度、可靠性和可缩放性，Figs. 8–15 检验温区与电流。跨技术倍数与优先权表述须另核同口径依据。

## INTERMAG

R23 的导入段没有独立 Introduction 标题，R28 有标题。同属会议短稿，保留两种呈现方式。

### R23　2023 · Xianzhe Chen　反铁磁矩控制

[Control of spin currents and antiferromagnetic moments via topological surface states for ultralow energy consumption](<../assets/library.html#open/Control of spin currents and antiferromagnetic moments via topological surface states for ultralow energy consumption.pdf>)

**从已知体系换到另一类对象，提出可迁移性问题**　无独立节名，导入 2 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| 导入1 · p1左 | 先叙述拓扑绝缘体和铁磁体体系中，磁矩怎样改变电阻信号、自旋流又怎样作用于磁矩。 | 把前作整理为两种相反方向的作用。下一段换对象，读者会自然追问这两件事能否保留。 |
| 导入2 · p1左 | 给反铁磁材料的抗干扰和高速潜力，再提出表面态与反铁磁矩能否实现相互控制。 | 导入止于物理问题与用途。摘要已预告主要结果，正文转入第一项实际观测。 |

**回到证据。** 独立摘要和 Index Terms 之后、首个编号节之前有两个导入段。编号 §I 已进入磁阻，后面的实验内容不并入导入。Figs. 1–2 分别回查读出和控制。

### R28　2024 · Puyang Huang　势垒厚度与 VCMA

[Enhancement of Voltage-Controlled Magnetic Anisotropy in Orthogonally-Magnetized CoFeB/MgO/CoFeB](<../assets/library.html#open/Enhancement of Voltage-Controlled Magnetic Anisotropy in Orthogonally-Magnetized CoFeB-MgO-CoFeB.pdf>)

**在已经有效的方案上，挑出尚缺实验的一个结构变量**　2 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 从存储需求、成熟电流写入方案的代价转向电压控制。已有工作利用相邻金属层的应变提高系数。厚势垒器件还具有电容特性，调整氧化层的设想需要实验。 | 用器件本身的物理性质解释为什么值得换一个优化变量，下一段只改变所点出的厚度。 |
| P2 · p1左 | 说明比较不同厚度样品，给 2.6 nm 时的系数，再用电容与频率依赖测量讨论体电容和界面电容的可能贡献。 | 先证明变量有用，再解释可能原因。与 R33 同样改变厚度，因主问题不同，验证量也不同。 |

**回到证据。** Fig. 2 看厚度与系数变化，Fig. 3 用电容响应检查解释。先陈述观测值，再说明可能来源。

## EDTM

### R08　2021 · Zewei Wang　低温 EDA 平台

[Designing EDA-Compatible Cryogenic CMOS Platform for Quantum Computing Applications](<../assets/library.html#open/Designing EDA-Compatible Cryogenic CMOS Platform for Quantum Computing Applications.pdf>)

**先定义设计工作在哪一步做不下去**　1 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 用一句给量子系统的噪声、带宽与功耗要求，第二句从缺低温模型和 PDK 导致工具覆盖不足，推导出跨温表征晶体管、无源器件和互连并接入常规 EDA 的必要性。 | 一段以需求清单结尾。正文按清单逐一交付，短文可省目录。对读 R09，长稿需要说明工具接入后能做哪些设计。 |

**回到证据。** 引言之后直接进入 FEOL，随后是 BEOL。Figs. 1–4 看组成，5–8 看使用。工具温区判断属于该文发表时的语境。

## CSTIC

### R30　2023 · Tongtong Luan　FinFET 寄生电阻优化

[FinFET Source/Drain Parasitic Resistance Optimization by TCAD Simulation](<../assets/library.html#open/FinFet Source-Drain Parasitic Resistance Optimization by TCAD Simulation.pdf>)

**把总性能瓶颈拆成可提取、可优化的分量**　2 段 · 明列 Xufeng Kou 通讯邮箱

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 先说明器件缩放后寄生电阻占比增大，有效电流受损。提出分项考察，交代已有电导积分法能提取分量，再写已有掺杂和退火手段后还需结构与工艺协同优化。 | 前人给了提取工具和部分降阻办法。本文的空间在于对准主导分量并看器件整体性能。 |
| P2 · p1左→右 | 明确用 TCAD 分出沟道与各寄生项，集中研究间隔层下方的电阻，点名沟槽深度、间隔层厚度、邻近距离和鳍宽，最后以直流与交流性能确定建议。 | 本段给出变量与选择标准，下一节先说明怎样提取。不要把某个分量最小直接写成器件整体最优。 |

**回到证据。** Figs. 1–2 看提取依据，Figs. 3–6 看结构扫描和直流、交流权衡。引言提出的是仿真优化任务，不把提取算法本身认作本文首创。

## ICSICT

### R25　2018 · Rusong Weng　供电噪声估计

[Deep Learning for Spatial Supply Noise Estimation in a Processor Chip](<../assets/library.html#open/Deep Learning for Spatial Supply Noise Estimation in a Processor Chip.pdf>)

**从现有估计方法依赖的假设中找缺口**　3 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 用供电网络图定义供电噪声，把电压偏差联系到时序和功能风险。Fig. 1 插在句中，正文两截仍属同段。 | 先说明为何要发现危险位置，再转向如何监测。 |
| P2 · p1左→右 | 直接传感只能看局部，线性重建能扩大覆盖，非线性负载会削弱其关联假设。另交代用历史事件间接预测的方法。 | 直接关联下一段的是“关联未必线性”。若重写，可把间接路线前移，让线性假设紧贴新方法。 |
| P3 · p1右 | 介绍能表达隐含关系的学习模型，末句落实到目标热点的噪声估计。 | 可压缩跨领域成功案例，把空间留给何种负载下应有改善、怎样与线性基线比较。 |

**回到证据。** Fig. 1 定义问题，Fig. 2 是表达方法，Figs. 4–6 与 Table II 才是胜负依据。新稿保留基线表现更好的工况。

## ISOCC

### R01　2024 · Jiapei Zheng　3T1C eDRAM

[A 28-nm 10.4-fJ/b Cryogenic embedded DRAM with 3T1C Gain Cell and MBIST at 4-Kelvin](<../assets/library.html#open/A 28-nm 10.4-fJ-b Cryogenic embedded DRAM with 3T1C Gain Cell and MBIST at 4-Kelvin.pdf>)

**由应用时间窗推导可以省掉哪一步**　3 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 由量子纠错的周期读出引出容量要求，再用 4 K 制冷预算约束功耗。 | 把应用收束到容量和功耗两个存储器选择标准。 |
| P2 · p1左 | 列出 eDRAM 的密度、功耗与可靠性理由，再提出读出数据存在时间很短，低漏电下可能不需要刷新。 | 最重要的一步是从使用时长推到结构简化。这里是带条件的可行性判断。 |
| P3 · p1左→右 | 提出 3T1C 增益单元，给 4 K 读写、保持和带宽测量。 | 用同一组任务量回应首段，正文再交代实现和测试。 |

**回到证据。** Figs. 1–4 和 Table I 回查结构、保持和读写。数据寿命与保持分布才决定何时可省刷新，不能仅凭中位保持时间给全体保证。读写能量标签需回原表复核。

## ICTA

### R11　2023 · Haoyuan Gao　低温数字锁相环

[INVITED PAPER: A 4.5-5.4GHz Digital Bang-Bang PLL for Cryogenic Applications](<../assets/library.html#open/INVITED PAPER A 4.5-5.4GHz Digital Bang-Bang PLL for Cryogenic Applications.pdf>)

**先列两个低温风险，再给两个不同层级的选择**　2 段 · 受邀

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 由低温收发系统中的同步时钟引出锁相环，指出阈值与直流工作点变化、闪烁噪声恶化这两件事。 | 读者会分别追问体系结构如何适应漂移、局部电路如何抑噪。 |
| P2 · p1左 | 先对照敏感模拟模块与数字标准单元，再给数字环路、跨温免额外调节以及振荡器的谐振处理。 | 前半回答架构选择，后半回答噪声。不要把振荡器指标写成整环指标。 |

**回到证据。** 本篇为受邀稿。Fig. 1 提前展示器件变化，Figs. 8–11 与表格分别验证振荡器和整环。段数和题头标识不移作普通稿规则。

## PEAC

### R26　2026 · Zeyu Wu　低温平面电感

[Design and Evaluation of Air-Coupled Planar Inductors for Cryogenic Voltage Regulators](<../assets/library.html#open/Design and Evaluation of Air-Coupled Planar Inductors for Cryogenic Voltage Regulators.pdf>)

**把三条已完成的工作合成一个尚未解决的设计选择**　6 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 由低温计算供电的高电流和长互连损失，推出末级变换器应靠近处理器，并列出瞬态、效率、密度和可靠性要求。 | 电源也要进入低温环境。下一段检查不同元件如何响应降温。 |
| P2 · p1左→右 | 铜和功率器件可能受益，磁芯材料的磁导率与损耗却随温度变化，引出空芯电感。 | 提出候选后需要主动交代它的短处。 |
| P3 · p1右 | 平面空芯结构有集成优势，室温下电感密度与电阻、占地相互制约。低温铜损变化和反耦合又同时影响稳态纹波与瞬态响应。 | 把问题从选一个标称电感改为联合选择几何和耦合。 |
| P4 · p1右 | 分别指出已有常温平面电感、统一耦合电感模型和低温磁芯变换器。前人各有一项，仍缺同时考虑几何、耦合、损耗和两温可行性的选型办法。 | 只有在上一段解释了变量彼此牵制后，“联合”才有创新意义。 |
| P5 · p1右 | 交代四相原型、两温有限元提取、稳态和瞬态等效评估，再从共同可行集选一套几何，最后以两温样机和损耗分解检验。 | 同一几何同时满足两个工况，比在两个温度各挑最好结果更贴近设计任务。 |
| P6 · p1右→p2左 | 独立安排设计、实验与结论，区分测得的波形、效率和估算的损耗。 | 让读者沿“选方案 → 验样机 → 解释收益”查证。 |

**回到证据。** Fig. 4 选双温可行几何，Figs. 8–10 回查波形、样机效率和估算损耗。两温效率峰值对应的电流不同。

## APCCAS

### R21　2024 · Zirui Wang　随机数发生器后处理

[A Lightweight Post-Processing Method for Voltage-Controlled MTJ based True Random Number Generator](<../assets/library.html#open/A Lightweight Post-Processing Method for Voltage-Controlled MTJ based True Random Number Generator.pdf>)

**在两次筛选中分清器件与系统的贡献**　3 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 从应用需求引出已有硬件实现，再将局限收束到规模与能耗。 | 下一段顺着实现开销寻找更紧凑的器件路线。 |
| P2 · p1左→右 | 承认替代器件已有优势，对照不同方案的额外操作和能量成本。 | 器件层优势不能保证实际系统质量，转到真实工况。 |
| P3 · p1右 | 指出实际条件带来两种质量问题，现行处理方案又在覆盖范围和实现代价间取舍，最后提出轻量方案与两类检验目标。 | 前两段是选择背景，本文贡献落在处理环节。新稿应明确各个评价量针对哪一组前作。 |

**回到证据。** 只分析写作结构。Fig. 1 定位本文模块，后续表格分别核实质量指标和实现代价。不同组对照不合并成同一倍数。

## DRC

### R34　2018 · Qiming Shao　室温电荷自旋转换

[Large Room Temperature Charge-to-Spin Conversion Efficiency in Topological Insulator/CoFeB bilayers](<../assets/library.html#open/Large Room Temperature Charge-to-Spin Conversion Efficiency in Topological Insulator-CoFeB bilayers.pdf>)

**选择一个关键量，用测法一致性保障比较**　1 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1通栏 | 从候选材料进入电荷到自旋的转换效率，解释该量与存储器写入电流的关系。随后先报室温结果及不确定度，再预告两种测法互核、材料测量和调节后的变化。 | 引言从“为什么这个量重要”直接进结果。两种测法等价性很少同文验证的说明放在 Results 开头，读时不要移到引言中。 |

**回到证据。** 单栏 p1 的 Introduction 到 Results 之间只有一段。p2 Figs. 1–2 看方法核对，后续图和 Table I 看材料比较。最高值等措辞要另行核文献条件。

## SIECPC

### R38　2011 · Guan Huang　硅上选择性生长

[Selectively-grown III-V Compound Semiconductor Nano/Micro Structures on Silicon for Optoelectronics Applications](<../assets/library.html#open/Selectively-grown III-V compound semiconductor nano-micro structures on silicon for optoelectronics applications.pdf>)

**从传统工艺的代价引出一条不同的应力释放路径**　2 段

| 段落与位置 | 本段写了什么 | 怎样衔接、为什么这样写 |
|---|---|---|
| P1 · p1左 | 单片光电集成需要硅上发光材料。先说 III–V 材料为何合适，再列晶格失配、热膨胀差异与极性不兼容带来的生长困难。 | 从功能要求推到材料界面，下一段比较怎样处理界面。 |
| P2 · p1左→右 | 回顾多种缓冲层及复杂度、成本负担。提出图形区域选择性生长，用边缘和侧壁松弛侧向应力，再预告异质结构发光与后文实验安排。 | 方法先回应工艺代价，再交代物理依据与功能证据。降低成本的预期仍需实际成本比较。 |

**回到证据。** Figs. 1–4 展示形貌，Fig. 5 给发光谱。形貌、缺陷判断和实现光源是不同层次，结尾只写已验证功能。
