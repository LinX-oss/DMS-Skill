# 第五部分与收尾逐段读图　会议 · 21 篇

[按文章类型选结构](section-five.md) · [重点图文对读](section-five-focus.md) · [期刊篇](section-five-journals.md) · [原件与版本](corpus.md)

P 只记实际第五部分的自然段，连同公式和紧随式后的未缩进说明合读。终为后续结论，补为已在前文收尾的原段复读，附为附录的引语及公式组。扫描件 R18 按原页版面定位。标题间的箭头可跨过中间章节。正文按 PDF 第 1 页起算，“图表页”另列图表所在页。“引”为本段明引，“承”为沿用前图，“参”为建议配读。最后一栏是教学判断。范文的写法与[官方投稿要求](venues.md)分别核查。

ISCAS R03、R18、R10、R31　/　MWSCAS R17、R35　/　CICC R02、R19　/　IEDM R37、R29　/　INTERMAG R23、R28　/　EDTM R08　/　CSTIC R30　/　ICSICT R25　/　ISOCC R01　/　ICTA R11　/　PEAC R26　/　APCCAS R21　/　DRC R34　/　SIECPC R38

## ISCAS

四篇都有 V。R03 在结论引比较表，R18 报芯片，R10 报处理器仿真，R31 仍在分层讨论实验。先判断样机或模型到了哪一级，再决定是否保留独立讨论。

### R03　2022 · Yongqi Hu　低温 DAC

[Cryo-CMOS Model-Enabled 8-Bit Current Steering DAC Design for Quantum Computing](<../assets/library.html#open/Cryo-CMOS Model-Enabled 8-Bit Current Steering DAC Design for Quantum Computing.pdf>)

**比较与结论**　V. Comparison and Conclusion

模拟与混合信号 · 会议论文

第四节末句留下低温杂散略差的例外。第五节把单项曲线缩成多指标表，读者能同时判断设计代价和用途。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p4右 | 首句报表，第二句锁定 10 K 归纳面积、线性、速率、功耗，末句把价值归回可靠低温模型对电路选型的帮助。 | 引 Table II。参 Fig. 10 的线性和 Fig. 11 的动态性能。 〔图表页 p4〕 | 140 MS/s、13.8 μW 和 DNL/INL 0.18/0.61 LSB 是后仿条目。110 MS/s 的 SFDR 另有条件。跨文献比较保留验证方式和各自速率。 |

### R18　2024 · Renhe Chen　异步 SAR ADC

[A 12-bit 75 MS/s Asynchronous SAR ADC with Gain-Boosting Dynamic Comparator](<../assets/library.html#open/A 12-bit 75 MS-s Asynchronous SAR ADC with Gain-Boosting Dynamic Comparator.pdf>)

**芯片结论**　V. Conclusion

模拟与混合信号 · 会议论文

第四节的比较表允许主张动态性能相近。第五节先把两项结构改动各自对应到一个时序或噪声问题，再报原型指标。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p4右 | 比较器指向增益与噪声，低延时逻辑为 CDAC 留出建立时间。接着报工艺、面积和 Nyquist 条件下的功耗与动态性能，再谈跨架构复用。 | 无直接图号。参 Figs. 7–9 和 Table II。扫描版按版面读。 〔图表页 p4〕 | 860 μW、SNDR 60.9 dB、SFDR 77.2 dB 可分别核查。正文结尾 FoM 为 11.7，表中为 12.7 fJ/转换步。按表注代入 860 μW、75 MS/s 与显示的 9.8 bit，复算约 12.86。若仅考虑 ENOB 保留一位小数，约 12.42–13.32 与 12.7 相容。11.7 须回原始计算核对。 |

### R10　2026 · Yumeng Yuan　低温 VLSI 流程

[Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing](<../assets/library.html#open/Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing.pdf>)

**流程结论**　V. Conclusion

设计自动化 · 会议论文 · Chang He 署名

第四节的时序图给频率上限，表格给相同频率下的功耗。把这两件事留在同一句，用两个条件各自约束一个收益。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p4右 | 第 1 句由器件与互连数据、库合成设计流程。第 2 句把处理器、77 K 仿真和两项结果放在一起。第 3 句移向用途。同行接排的资助句单列为编辑信息。 | 无直接图号。参 Fig. 8 和 Table I。 〔图表页 p4〕 | 等供电时最高频率约升 33%，250 MHz 时功耗约降 10.8%。不要把两个工作点写成同时达成。对照是两套温度和设计配置，不能单独归功于某一项建库操作。 |

### R31　2026 · Tianhao Chen　全并行 Ising 机

[Fully Parallel Ising Machine with MRAM based p-bit Probabilistic Simulated Annealing](<../assets/library.html#open/Fully Parallel Ising Machine with MRAM based p-bit Probabilistic Simulated Annealing.pdf>)

**分层实验与讨论**　V. Experiments and Discussion → VI. Conclusion

存储与计算 · 会议论文

第四节已说明一周期一次迭代。第五节将轮数、面积、一次任务的时间和能耗分开组织。以下只看实验报告与图表对应。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p3右 | 交代评估用途、算例来源、初始条件、重复边界和默认设置。 | 无直接图号。参 Fig. 5 图注。 〔图表页 p4〕 | 让读者知道各组结果来自什么样本。后文软件统计与电路仿真分母不同。 |
| P2 · p3右 | A 首个小标题带入折中曲线。先写明显变化区，再写收益趋缓处和硬件代价。 | 引 Fig. 5a。 〔图表页 p4〕 | 选择依据同时包含收益和代价，图注要写清各曲线的单位。 |
| P3 · p3右 | 第二段给消融样本量和成功判据，报告成功比例、平均值和长尾。 | 引 Fig. 5b。 〔图表页 p4〕 | 同一批软件统计支持组件作用。平均值与成功率分句，注明未完成样本如何计入。 |
| P4 · p3右 | 第三段用二维图区分较平坦的区域与单一最小点，再讨论敏感性。 | 引 Fig. 5c。 〔图表页 p4〕 | 稳定性看邻域，单点仅说明本次扫描的较优位置。迁移到建模时标清筛选集。 |
| P5 · p4左 | 第四段在同一来源图样的不同规模上比较分布和随规模变化的走势。 | 引 Fig. 5d，图注补每点重复数。 〔图表页 p4〕 | 同一图样族有限规模的经验走势只写成所测区间内的观察。 |
| P6 · p4左 | B 先给工艺与单元布局，再写单元面积和归一化后的文献比较。 | 引 Fig. 5e，参 Table I 脚注。 〔图表页 p4〕 | 布局尺寸、归一化单元面积和整机面积分开。按纸面栏序阅读，PDF 文本层把下段首句提前了。 |
| P7 · p4左→4右 | 另列 100 次电路仿真，给任务时间和包含控制的能量，补单元功耗与分布。 | 引 Fig. 5f。 〔图表页 p4〕 | 模拟次数、频率、能量边界和单元功耗是不同字段。软件图的重复数不能借给硬件仿真。 |
| P8 · p4右 | 最后将同类文献放进表，按频率、时间、能效、面积逐项归纳。 | 引 Table I。 〔图表页 p4〕 | 表中工艺、规模、连接与精度有差别。跨工作位置和同设置消融各自回答一个问题。 |
| 终1 · p4右 | VI 先把实现与电路仿真并列，再总结所见趋势，随后提出扩大范围的计划。 | 无直接图号。参 Fig. 5 和 Table I。 〔图表页 p4〕 | 结论沿用软件与电路仿真的身份。应用范围的外推保留为计划。 |

## MWSCAS

R17 在 V 用规格和时域测试配对。R35 在 IV 以任务覆盖表和环振收尾。芯片稿给同一工作点，自动化稿给同一任务下可核对的能力。

### R17　2026 · Yiyao Zhu　低温宽带放大器

[A 1.08 mW 0.1 MHz–2.5 GHz Wideband Cryogenic SiGe LNA With 1.54–6 K Noise Temperature for SNSPD Readout](<../assets/library.html#open/A 1.08 mW 0.1 MHz-2.5 GHz Wideband Cryogenic SiGe LNA With 1.54-6 K Noise Temperature for SNSPD Readout.pdf>)

**芯片结论**　V. Conclusion

传感与读出 · 会议论文 · Xufeng Kou 明列通讯邮箱

第四节从散射参数与噪声走到一次脉冲。结论先收回目标频段，再以同类信号的时域响应验证应用。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p4右 | 六句依次为工艺和负载、两级结构及增益匹配、噪声与开销、压缩点、时域响应、阵列前端用途。每个规格跟自己的条件。 | 无直接图号。参 Figs. 7–8、Table I，再看 Fig. 9b 输入输出波形。 〔图表页 p4〕 | 4 K 下 0.1 MHz–2.5 GHz 内同时讨论 19–23 dB 和匹配。23.17 dB 来自脉冲幅值比。按目标带宽写优势，保留重新偏置和 1.08 mW 的条件。 |

### R35　2026 · Chang He　物理引导解耦网络提参

[Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling](<../assets/library.html#open/Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling.pdf>)

**已在第四节收束**　无第五节 · IV. Conclusion

神经网络与建模 · 会议论文 · Chang He 署名

Chang He 一作。第三节最后用环振把参数带进电路，结尾从应用验证回到提参方法，用横表判断工作覆盖了哪些任务。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p4右 | 先说方法，再让 Table I 给出以往方案各自缺的能力。中句写轻量网络替换了什么，倒数第二句由 101 级环振约束可用性，最后保留 FinFET 迁移设想。 | 引 Table I。参 Fig. 8 角点和芯片结果、Figs. 4、7 的建模依据。 〔图表页 p4、p3〕 | 另一个 FCN 也有高自动化。这里的差异是多温、标称与统计、流片核对的组合。表缺同任务用时和误差，结尾不加速度或精度排名。 |

## CICC

两篇用正文末段兼作结论，p1 的末句都可回 p2 的比较图。保留对照对象和主要代价，图号需适配图版排在后页的阅读顺序。

### R02　2025 · Xingyu Qi　深低温温度传感器

[A PMOS-Based Deep Cryogenic CMOS Temperature Sensor Achieving a Range from 10K to 410K with a Relative Inaccuracy of 0.5% (3σ)](<../assets/library.html#open/A PMOS-Based Deep Cryogenic CMOS Temperature Sensor Achieving a Range from 10K to 410K with a Relative Inaccuracy of 0.5- -3--.pdf>)

**末段兼结论**　无第五节 · 实测末两段

传感与读出 · 会议论文

前面给校准和残差，最后两段用两张比较图完成结论。正文和图版分居两页。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p1右 | 先将最低温度和相对误差变成同时满足的条件，接着给文中首次判断。 | 引 Fig. 5 右，参 Fig. 4。 〔图表页 p2〕 | 10 K 是最低点，0.5% 属 10–410 K 全范围，两者并列才有定位意义。图内比较范围与首创检索范围分开。 |
| 补2 · p1右 | 由 BJT、电阻、MOS 三类参照转到绝对误差两端与功耗，最后说片上测温适用性。 | 引 Fig. 6，版面为横表。 〔图表页 p2〕 | +1.1/−0.9 K 的不对称应保留。末句选量子控制或探测器作应用，避免把候选用途写成系统验证。 |

### R19　2025 · Yongqi Hu　级联锁相环噪声与杂散抵消

[A Fractional-N Cascaded PLL Employing the Calibration-free Noise-and-Spur Cancellation Technique](<../assets/library.html#open/A Fractional-N Cascaded PLL Employing the Calibration-Free Noise-and-Spur Cancellation Technique.pdf>)

**末段兼结论**　无第五节 · 芯片实测末段

模拟与混合信号 · 会议论文

上段完成抵消路径开关对比，末段把芯片放到同类设计里。与 R15 的长文对读可见篇幅如何改变证据分配。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p1右 | 用 In conclusion 接横表。总功耗作主干，三个分项放在括号，随后给综合指标、校准条件与迁移设想。 | 引 Fig. 6，参 Fig. 5 的开关谱。 〔图表页 p2〕 | 0.32、2.86、1.30 mW 合为 4.48 mW。−251.4 dB 是 FoM。具体路径带来多少改善仍需回看同片开关。 |

## IEDM

R29、R37 的 V 各两句。第一句保留平台或结构，第二句用观察引出应用空间。正文 p2，主要证据图 p4，辅助场和推算条件从前文取回。

### R37　2021 · Fenghua Xue　窄带半导体异质结

[Narrow-Band Semiconductor Heterostructures for Efficient Spintronic Memory Device Applications](<../assets/library.html#open/Narrow-Band Semiconductor Heterostructures for Efficient Spintronic Memory Device Applications.pdf>)

**材料结论**　V. Conclusion

磁性器件与材料 · 会议论文

第四节在辅助磁场下给出翻转并换算阈值。结论缩回材料平台，以结构、输运、转矩和潜力四层关系收尾。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 | 第一句把能带弯曲、量子限域写成高迁移率与强自旋轨道耦合的来源。第二句用高转矩效率和低翻转电流作主语，说明潜在应用。 | 无直接图号。参 Figs. 11–15 的转矩提取及 Figs. 16–20 的翻转和文献比较。 〔图表页 p4〕 | 留住室温、面内辅助场 300 mT 和换算假设。比较柱图支撑在所列材料中的相对位置，速度和系统能耗留作前景。 |

### R29　2024 · Puyang Huang　无场翻转 MRAM

[Field-Free Rashba-Type Crystal Torque MRAM with High Efficiency and Thermal Stability](<../assets/library.html#open/Field-Free Rashba-Type Crystal Torque MRAM with High Efficiency and Thermal Stability.pdf>)

**阵列结论**　V. Conclusion

磁性器件与材料 · 会议论文

第四节以缩尺度和加背栅估算作结。末节只保留材料平台与宽温读写，将电控的系统含义降到可能用途。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 | 第 1 句以阵列为主语报材料堆栈和目标。第 2 句让已展示的宽温无场操作作前提，转到三端与电场可控性对存算一体的可能意义。 | 无直接图号。参 Figs. 12–15 的阵列证据、Figs. 16–17 的估算。 〔图表页 p4〕 | 宽温读写与背栅调控属两类证据。推算的 11.2% 不作缩尺度阵列实测，末句用 may 留出验证距离。 |

## INTERMAG

R23 以控制条件区分解释，R28 以独立结论说明设计方向。短稿选择更能支撑贡献的最后一个动作。

### R23　2023 · Xianzhe Chen　反铁磁矩控制

[Control of spin currents and antiferromagnetic moments via topological surface states for ultralow energy consumption](<../assets/library.html#open/Control of spin currents and antiferromagnetic moments via topological surface states for ultralow energy consumption.pdf>)

**末段兼结论**　无第五节 · II 末段

磁性器件与材料 · 会议短稿

前面给磁矩切换观察。最后一段通过两项控制区分竞争解释，然后进入文末。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p2左→2右 | 让两个解释先对电流反向作出可区别的预期。再换脉冲极性和磁场，末句把观察放回已有材料研究。 | 引 Fig. 2a、c，再回 b。 〔图表页 p2〕 | 1 T 下随极性变化，5 T 下近乎不变。把另一种机制在哪个条件下难以解释现象写清，优于仅报低电流。 |

### R28　2024 · Puyang Huang　势垒厚度与 VCMA

[Enhancement of Voltage-Controlled Magnetic Anisotropy in Orthogonally-Magnetized CoFeB/MgO/CoFeB](<../assets/library.html#open/Enhancement of Voltage-Controlled Magnetic Anisotropy in Orthogonally-Magnetized CoFeB-MgO-CoFeB.pdf>)

**已在第四节收束**　无第五节 · IV. Conclusion

磁性器件与材料 · 会议短稿

前文已有膜厚与电容响应，结论三句分别管量化对象、可能原因和可调参数。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p2右 | 先写正交磁化结构中的厚度变量，再以界面电容接系数增强，最后落到势垒设计指导。 | 无直接图号。参 Fig. 2b 和 Fig. 3。 〔图表页 p2〕 | 限定在实测厚度点与材料堆栈。中间点优于两侧支持局部选择，连续区间的最优点需加密扫描。 |

## EDTM

R08 无编号标题，末节由 10–298 K 的平台和数字、模拟两个设计例子收束到其他用途。多个电路给覆盖度，不虚构共同提升率。

### R08　2021 · Zewei Wang　低温 EDA 平台

[Designing EDA-Compatible Cryogenic CMOS Platform for Quantum Computing Applications](<../assets/library.html#open/Designing EDA-Compatible Cryogenic CMOS Platform for Quantum Computing Applications.pdf>)

**平台结论**　无编号 · Conclusion

设计自动化 · 会议论文

第四个标题用存储和射频两个例子检验设计平台。末节按器件与互连、平台、电路、潜在复用逐步放大范围。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 | 先用完成时交代随温表征。Based on 把 10–298 K 平台放在句首，引出 SRAM 和 LNA 两个落点。末句用 may 谈其他低温应用。 | 无直接图号。参 Figs. 5–6 的存储设计与 Figs. 7–8、Tab. 1 的放大器。 〔图表页 p3〕 | 数字和模拟分别与各自规格比较。完成两个电路设计能说明流程覆盖面，系统级部署仍是后续验证。 |

## CSTIC

R30 将四个几何参数压成窗口。逐一反查横轴正方向、单一分量与整体目标，尤其注意正文与结尾方向相反的情形。

### R30　2023 · Tongtong Luan　FinFET 寄生电阻优化

[FinFET Source/Drain Parasitic Resistance Optimization by TCAD Simulation](<../assets/library.html#open/FinFet Source-Drain Parasitic Resistance Optimization by TCAD Simulation.pdf>)

**已在第四部分收束**　无第五节 · 无编号 Conclusion

器件与建模 · 会议论文 · Xufeng Kou 明列通讯邮箱

第三部分按工艺旋钮扫参。结论保留提取方法、主要电阻、DC/AC 判据和尺寸窗口，便于复用为工艺建议。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p3右 | 由分阻转到 Rspa，再列四项几何因素和两类性能。末句用数值区间作结，保留近似量。 | 无直接图号。参 Figure 2 和 Figures 3–6。核方向优先看 Figure 6a，核取舍看 6b。 〔图表页 p2、p3〕 | 结论的鳍宽方向与第三部分相反。6a 中 ΔRspa 随鳍宽增加而下降。5.1–5.3 nm 是折中窗口，勿写成单项电阻最小值。 |

## ICSICT

R25 把优势最明显的非线性条件提前放进结果句。建模稿保留原方法仍可用的区域，结尾才有选型价值。

### R25　2018 · Rusong Weng　供电噪声估计

[Deep Learning for Spatial Supply Noise Estimation in a Processor Chip](<../assets/library.html#open/Deep Learning for Spatial Supply Noise Estimation in a Processor Chip.pdf>)

**建模结论**　V. Conclusion

神经网络与建模 · 会议论文

第四节最后先承认旧法适用区间。结论把优势条件嵌进结果句，读者能直接判断自己的负载是否适合换方法。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p4左 | 首句定输入和每个热点的预测任务。第 2 句用目的状语引入 α 幂律负载。第 3 句先交代基准集和非线性条件，再并列精度与负载变化下的稳健性。 | 无直接图号。参 Figs. 4–6 与 Tables I–II。 〔图表页 p3、p4〕 | 19 个算例内按相同负载、非线性程度和指标比较。近线性轻载时保留旧法适用性，曲线交叉时说明从何处开始受益。 |

## ISOCC

R01 先压缩三个实现特征，再以面积和每比特读写能量落地。核对原始单位和取整规则。

### R01　2024 · Jiapei Zheng　3T1C eDRAM

[A 28-nm 10.4-fJ/b Cryogenic embedded DRAM with 3T1C Gain Cell and MBIST at 4-Kelvin](<../assets/library.html#open/A 28-nm 10.4-fJ-b Cryogenic embedded DRAM with 3T1C Gain Cell and MBIST at 4-Kelvin.pdf>)

**已在第四节收束**　无第五节 · IV. Conclusion

存储与计算 · 会议论文

实测段给温度扫描和比较表，终段挑选能说明单元为何适合控制器的指标。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p2右 | 先点应用和单元，再并列紧凑、免刷新与内建自测，末句以面积和读写两项结果定量。 | 无直接图号。参 Figs. 3–4 和 Table I。 〔图表页 p2〕 | 0.378 μm² 指单元。读写 fJ/b 是能量，原文用 power。读能量正文为 4.95，结尾 4.9，复用时取同一精度。 |

## ICTA

R11 用两层对象收尾。先保留整环运行条件，再提振荡器噪声，把对应的测试温度带回各自句中。

### R11　2023 · Haoyuan Gao　低温数字锁相环

[INVITED PAPER: A 4.5-5.4GHz Digital Bang-Bang PLL for Cryogenic Applications](<../assets/library.html#open/INVITED PAPER A 4.5-5.4GHz Digital Bang-Bang PLL for Cryogenic Applications.pdf>)

**已在第四节收束**　无第五节 · IV. Conclusion

模拟与混合信号 · 会议受邀稿

第三节同时报部件和环路，结尾重新选择应用温度，突出无需额外调整的条件。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p4左 | 先定 77 K，用模型指导带出供电与偏置设置，再插入振荡器闪烁噪声，末句回到实测。 | 无直接图号。参 Fig. 9、Table I 和 Fig. 11、Table II。 〔图表页 p3、p4〕 | 固定设定工作的能力可与需要再调的方案比较。4.2 K 下的单模块数据与 77 K 整环结果分别给温度。 |

## PEAC

R26 先说明优化未损失哪项约束，再区分峰值、最大输出和固定负载损耗。比较两条效率曲线时同时记下两个横坐标。

### R26　2026 · Zeyu Wu　低温平面电感

[Design and Evaluation of Air-Coupled Planar Inductors for Cryogenic Voltage Regulators](<../assets/library.html#open/Design and Evaluation of Air-Coupled Planar Inductors for Cryogenic Voltage Regulators.pdf>)

**已在第四节收束**　无第五节 · IV. Conclusion

电能变换 · 会议论文

第三节比较效率与损耗，结论沿几何约束、双温电阻、样机和可交付电流推进。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p6左→6右 | 在瞬态和稳态电感约束下解释绕组电阻下降。接样机尺寸、测试频率、两个拟合峰值及对应负载，再给最大展示电流与应用定位。 | 无直接图号。参 Fig. 9 的实测点和拟合以及 Fig. 10 的同电流损耗估算。 〔图表页 p6〕 | 室温 73.91% 和 77 K 下 85.19% 相差 11.28 个百分点，分别在约 40 和 72 A。300 A 只表示最大演示电流。 |

## APCCAS

R21 收回前文已报告的评价，将后续应用独立表述。只学习段落功能和主张范围。

### R21　2024 · Zirui Wang　随机数发生器后处理

[A Lightweight Post-Processing Method for Voltage-Controlled MTJ based True Random Number Generator](<../assets/library.html#open/A Lightweight Post-Processing Method for Voltage-Controlled MTJ based True Random Number Generator.pdf>)

**已在第四节收束**　无第五节 · IV. Conclusion

存储与计算 · 会议论文

末段按观察、已报告的评估、后续用途组织。本篇只取结尾的行文结构。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p4右 | 起句回扣前文现象和作者交付。第二句压缩已给出的评价，末句把未覆盖对象放到潜在应用。 | 无直接图号。参 Fig. 7、Tables I–II 的报告范围。 〔图表页 p4〕 | 结论中的比较只限所列平台、样本和测试项目，迁移判断单列。 |

## DRC

R34 在 Results 末段完成证据换算，另用一句指向应用。指明哪些来自作者测量，哪些依靠引用。

### R34　2018 · Qiming Shao　室温电荷自旋转换

[Large Room Temperature Charge-to-Spin Conversion Efficiency in Topological Insulator/CoFeB bilayers](<../assets/library.html#open/Large Room Temperature Charge-to-Spin Conversion Efficiency in Topological Insulator-CoFeB bilayers.pdf>)

**末段兼结论**　无第五节 · Results 末两段

磁性器件与材料 · 会议论文

正文最后一组数据与应用句相邻。共同分母没有固定以前，不宜先报改进倍数。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p1通栏 | 用两种扫描排查干扰并交叉估量，然后把整层叠堆的归一化切换到材料层。 | 引 Figs. 3–6、Table I。 〔图表页 p2〕 | 中心值 0.75 与 8.33 取决于电流分配定义。不能将两种归一化相除当作相对基线提升。 |
| 补2 · p1通栏 | 单句把自己的转换结果与文献已展示的翻转并列，再指向存储用途。 | 承 Table I，另引 [7]–[8]。 〔图表页 p2〕 | 把动作归还给各自来源，再谈可能的联合用途。 |

## SIECPC

R38 区分形貌观察、缺陷推断和发光器件设想。末句可用工艺条件收口，避免提前声称器件已经实现。

### R38　2011 · Guan Huang　硅上选择性生长

[Selectively-grown III-V Compound Semiconductor Nano/Micro Structures on Silicon for Optoelectronics Applications](<../assets/library.html#open/Selectively-grown III-V compound semiconductor nano-micro structures on silicon for optoelectronics applications.pdf>)

**已在第四节收束**　无第五节 · IV. Conclusion

器件与建模 · 会议论文

从形貌与发光两类证据回到选择性生长，最后明确离器件还差哪些工艺。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p3右 | 首句锁定硅上选择性生长成果。接晶面与缺陷推断，再写观察到的 PL，最后列结构设计、平坦化和加工条件。 | 无直接图号。参 Figs. 3–4 的 SEM 与 Fig. 5 的 PL。 〔图表页 p3〕 | 形貌与光学表现分别报告。缺陷密度下降需要直接计数或专门表征，发光器件实现保留将来语气。 |
