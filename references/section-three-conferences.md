# 第三部分逐段读图　会议 · 21 篇

[按文章类型选结构](section-three.md) · [重点图文对读](section-three-focus.md) · [期刊篇](section-three-journals.md) · [原件与版本](corpus.md)

P 按正文段落定位，公式和无缩进的紧随解释合读。编号条目、操作模式和补读单独标出。节名按原文，功能分段在各篇开头说明。刊会提示来自本批范文，投稿标准另查 [官方要求](venues.md)。表中“引”指本段原文直接点名，“承”沿用前面已引图，“参”是便于理解的配读建议。页码从本机 PDF 第 1 页起，表示正文所在页，图可排在别页。“图表页”另给对应图表所在 PDF 页，图号相邻且同页时只列一次。最后一栏结合实例给出学习判断。英文节名统一大小写与断词，个别明显拼写按正文还原。

ISCAS R03、R18、R10、R31　/　MWSCAS R17、R35　/　CICC R02、R19　/　IEDM R37、R29　/　INTERMAG R23、R28　/　EDTM R08　/　CSTIC R30　/　ICSICT R25　/　ISOCC R01　/　ICTA R11　/　PEAC R26　/　APCCAS R21　/　DRC R34　/　SIECPC R38

## ISCAS

R03、R18、R10 都从器件或模块进入实现，R31 进入方法。看系统图中改了哪处、哪一项验证留到后面。

### R03　2022 · Yongqi Hu　低温 DAC

[Cryo-CMOS Model-Enabled 8-Bit Current Steering DAC Design for Quantum Computing](<../assets/library.html#open/Cryo-CMOS Model-Enabled 8-Bit Current Steering DAC Design for Quantum Computing.pdf>)

**电路与架构**　III. DAC Architecture and Cryogenic Design

模拟与混合信号 · 会议论文

第二节把模型核到环振。第三节从架构选择落到低温下最容易失效的片上基准，再处理数字时序。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2左 A | 先说明电流舵在性能与复杂度之间的取舍。 | 无新图。 | 为架构选择给准则。 |
| P2 · p2右 A | 拆解高四位温度计码、低四位二进制及配套模块。 | 引 Fig. 4、Table I。 〔图表页 p2〕 | 规格表定义约束，尚未提供测得优势。 |
| P3 · p2右→3左 B | 外部基准受温差和噪声影响，冻结还会改变片上反馈的适用性。 | 承 Fig. 4，文献对照。 〔图表页 p2〕 | 先说现有路径为何受限。 |
| P4 · p3左 B | 提出片上自偏置，沿支路交代工作区、失配、阈值漂移、尺寸和无电阻实现。 | 引 Fig. 5。 〔图表页 p2〕 | 模型指导如何选偏置与尺寸，同时承认面积代价。 |
| P5 · p3左→3右 C | 解释两路译码与延时配平。 | 承 Fig. 4。 〔图表页 p2〕 | 从静态参考转到动态一致性。 |
| P6 · p3右 C | 沿差分开关读控制电平与不会同时关断的条件。 | 引 Fig. 4。 〔图表页 p2〕 | 把低功耗、稳定和面积写成设计目的，数值看后节。 |

### R18　2024 · Renhe Chen　异步 SAR ADC

[A 12-bit 75 MS/s Asynchronous SAR ADC with Gain-Boosting Dynamic Comparator](<../assets/library.html#open/A 12-bit 75 MS-s Asynchronous SAR ADC with Gain-Boosting Dynamic Comparator.pdf>)

**电路与架构**　III. Circuit Implementation

模拟与混合信号 · 会议论文

第二节已在可比功耗或噪声下比较两种比较器。此处依据版面图像读整个 ADC，回答怎样把局部收益保留到采样与版图。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 A | 用总图串起比较器、采样开关、冗余 CDAC、切换方案与异步逻辑。 | 引 Fig. 3。 〔图表页 p3〕 | 每项选择对应线性、建立、能量或延时。 |
| P2 · p2右→3右 B | 拆一个周期的时间预算，再沿关键路径和相位图解释寄存器何时捕获结果。 | 引 Fig. 4(a/b)，红线与时序对读。 〔图表页 p3〕 | 用缩短的逻辑路径解释留给 CDAC 的时间。速度看后节测试。 |
| P3 · p3右 C | 寄存器靠近比较器，同权电容分组，屏蔽层减小互连不均衡。 | 引 Fig. 5、Fig. 6。 〔图表页 p3〕 | 整片位置图与单元剖面分别回答时延与匹配。 |

### R10　2026 · Yumeng Yuan　低温 VLSI 流程

[Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing](<../assets/library.html#open/Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing.pdf>)

**设计规则**　III. Cryogenic Standard Cell Library Design

设计自动化 · 会议论文 · Chang He 署名

第二节产出低温器件与互连库。第三节解释这些变化如何改写单元设计，从四条规则到一个 DFF，再到 17 种门。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 | 先给传统库的温区，再列器件选型、栅长、宽比与栅指数量。 | 无新图。 | 把下一步拆成可独立核查的设计决策。 |
| P2 · p2右 | SVT 阈值接近供电，针对过驱动不足选 ULVT，最后检查漏电。 | 引 Fig. 4a–d。先阈值与驱动，再查关断代价。 〔图表页 p3〕 | 选择依据是同温器件之间的余量和代价。 |
| P3 · p3左 | 解释室温最短栅长的漏电限制，转入低温放宽条件，以 35 到 30 nm 说明阈值变化。 | 引 Fig. 4e。 〔图表页 p3〕 | 把温区差异改写成可执行的栅长规则。 |
| P4 · p3左 | 较宽器件在低温有更多驱动增益。在保持目标驱动的前提下减少并联的栅指数量，说明版图和寄生的预期变化。 | 引 Fig. 4f。 〔图表页 p3〕 | 写清保持不变的是驱动要求。寄生收益另需验证。 |
| P5 · p3右 | 两极性电流增强不同，推到宽比由 1.2 调至约 1.3，再说明时序目的。 | 引 Fig. 5a。 〔图表页 p3〕 | 从 11.9% 与 4.1% 的不对称推导尺寸选择。原文上下拉器件命名须另核。 |
| P6 · p3右 | 把四项调整并入一个 77 K DFF，报面积、功耗和速度。 | 引 Fig. 5b。 〔图表页 p3〕 | 给组合结果，避免将三项收益全归给单项调整。 |
| P7 · p3右→4左 | 扩大到 17 种门，先报平均 EDP 再举高收益门。 | 引 Fig. 6。比较 77 K 优化 ULVT 与 298 K LVT。 〔图表页 p3〕 | 平均降低 27% 包含温度和选型差异。三项 34% 个例应与均值和其余门的分布同读。 |

### R31　2026 · Tianhao Chen　全并行 Ising 机

[Fully Parallel Ising Machine with MRAM based p-bit Probabilistic Simulated Annealing](<../assets/library.html#open/Fully Parallel Ising Machine with MRAM based p-bit Probabilistic Simulated Annealing.pdf>)

**方法与评估**　III. Probabilistic Simulated Annealing

存储与计算 · 会议论文

第二节提供器件概率特性。本节说明算法目标、实现代价和待核验主张，验证位置由后节承担。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2左 | 承接器件随机性，概括目标及两项改动。 | 引 Fig. 3。 〔图表页 p2〕 | 先列图中将要逐项解释的设计目的。 |
| P2 · p2左 A | 交代标准问题表述和变量。 | 式 (1)–(2)，无新图。 | 给各方案共同的符号。 |
| P3 · p2左→2右 A | 解释并行组织与作者预期的时间和硬件收益。 | 承 Fig. 3，配式。 〔图表页 p2〕 | 单步并行度与总体求解表现需要分别验证。 |
| P4 · p2右 B | 从电路实现负担引入简化，并交代取舍。 | 无新图，配式。 | 把资源约束写进方法选择。 |
| P5 · p2右 C | 用尚存的限制引出第二项改动，指明验证位置。 | 引 Fig. 3，前指 V-A。 〔图表页 p2〕 | 方法与实证分节，段尾给出检验去向。 |

## MWSCAS

R17 的同一张图承载多段设计理由，R35 从架构对照一直走到电路核验。篇幅按证据任务分配。

### R17　2026 · Yiyao Zhu　低温宽带放大器

[A 1.08 mW 0.1 MHz–2.5 GHz Wideband Cryogenic SiGe LNA With 1.54–6 K Noise Temperature for SNSPD Readout](<../assets/library.html#open/A 1.08 mW 0.1 MHz-2.5 GHz Wideband Cryogenic SiGe LNA With 1.54-6 K Noise Temperature for SNSPD Readout.pdf>)

**电路与架构**　III. Proposed Cryo-LNA Circuit Design

传感与读出 · 会议论文 · Xufeng Kou 明列通讯邮箱

第二节把低温测量写回器件模型，本节解释设计者据此怎样给增益、带宽和保护分配电路。性能验证在第四节。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 A | 先给两级结构，再由增益目标解释级数、独立偏置和尺寸差异。 | 引 Fig. 3。 〔图表页 p2〕 | 逐一指明可调端和功能，20 dB 是目标。 |
| P2 · p2右 A | 从瞬态带宽引出电感峰化，依次说明输入反馈与级间网络。 | 承 Fig. 3。 〔图表页 p2〕 | 分清各元件负责的匹配、增益与平坦度。 |
| P3 · p2右→3左 B | 将 ESD 视作输入支路，分出容性与耗散影响，给补偿元件和噪声限制。 | 引 Fig. 3。 〔图表页 p2〕 | 主动说明加保护的代价，给后文 S 参数和噪声验证问题。 |
| P4 · p3左 B | 分两级交代负载，前级展宽，后级面向输出匹配与振铃。 | 承 Fig. 3。 〔图表页 p2〕 | 不加额外直流功耗是该峰化手段的设计理由，整机功耗需另测。 |

### R35　2026 · Chang He　物理引导解耦网络提参

[Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling](<../assets/library.html#open/Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling.pdf>)

**自动化建模**　III. Deep Learning Methodology for Cryogenic CMOS Compact Modeling

神经网络与建模 · 会议论文 · Chang He 署名

第二节留下跨温区测试库。第三节先说明传统提参做什么，再解释哪些量交给网络、为什么拆分、如何回到器件与电路。Fig. 4 比方案，Figs. 5–8 逐层检查适用范围。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2左→2右 | 从传统优化的偏置与温度覆盖写起，保留物理约束，改动参数获取方式，预告三步。 | 无新图。参 Fig. 4 看模型分工。 〔图表页 p3〕 | 用已有工作定义共同任务，下一段解释进入提参前先处理什么。 |
| P2 · p2右 A | 默认温度模型在低温会失真，先停用相应方程，清除内建温度系数。 | 无新图。 | 交代物理参数的起点，让读者知道后续网络负责哪些变化。 |
| P3 · p2右 A | 从 I–V 数据提取转移、输出、体偏与工艺变异四组量，分别说明它们约束的行为。 | 引 Fig. 3。读每个标注点对应的物理量。 〔图表页 p2〕 | 按要识别的效应组织输入，第四组为统计验证预留位置。 |
| P4 · p2右→3左 B | 先报整体网络扩宽、延长训练仍难收敛，再解释冲突，提出按物理关联划分输入和输出，举体偏阈值差。 | 引 Fig. 4a/b。上下行各放结构与 MAE，两张误差图的横轴分别止于 1000、200 轮。 〔图表页 p3〕 | 把失败现象放在方法前面。结构、训练预算与损失都可能改变，不能据图折算同预算加速倍数。 |
| P5 · p3左→3右 B | 从分组推进到组内结构，以最复杂的 256–512–256 为例，再交代加权损失和 MAE。 | 引 Fig. 4b。正文报 50 轮后 MAE 低于 0.06，图注另述 200 轮内的表现。 〔图表页 p3〕 | 区分达到阈值、训练终点和运行时间。结构动机与单项消融要分开写。 |
| P6 · p3右 C | 固定 4.2 K，先看代表性 NMOS 多偏置曲线，再给所评估两种极性的平均 RMS 拟合误差。 | 引 Fig. 5。转移和输出分列，测量与仿真叠绘。 〔图表页 p3〕 | 代表图说明拟合形态，低于 6% 的总体数字另有样本范围。 |
| P7 · p3右→4左 C | 回扣 IN4，比较局部失配和全局变化。先测量相对室温增加 17% 和 10%，再按同序给仿真 20% 和 9%。 | 参 Fig. 6。正文未直接点图号，左、右分别示局部与全局，图为 1000 次 Monte Carlo。 〔图表页 p4〕 | 配对顺序让读者直接读出偏差。单管拟合之外再检验统计行为。 |
| P8 · p4左 D | 从离散温度的参数转向连续温标，每参数配轻量网络，按量纲列误差。 | 引 Fig. 7。阈值及统计量用 mV，饱和电流及归一化变化用百分比。 〔图表页 p4〕 | 写清覆盖温区与指标。连续拟合本身不能证明留出温度预测。 |
| P9 · p4左→4右 E | 以 101 级环振承接模型卡，核对流片频率随温度的变化，再给工艺角范围。 | 引 Fig. 8。实测对仿真与 TT、FF、SS 曲线分开读。 〔图表页 p4〕 | 频率预测误差在 10% 以内只对应这里验证的电路。仿真工艺角提供设计参考。 |

## CICC

这两篇没有单独第三节。按样片与测量起点定位，正文段落可调度多个图页，句中保留面板方位。

### R02　2025 · Xingyu Qi　深低温温度传感器

[A PMOS-Based Deep Cryogenic CMOS Temperature Sensor Achieving a Range from 10K to 410K with a Relative Inaccuracy of 0.5% (3σ)](<../assets/library.html#open/A PMOS-Based Deep Cryogenic CMOS Temperature Sensor Achieving a Range from 10K to 410K with a Relative Inaccuracy of 0.5- -3--.pdf>)

**电路实测**　无独立节名 · 温度传感器测试与比较

传感与读出 · 会议论文

第二单元把三次采样组合成主要由阈值决定的输出码。按论证从样片测试划到文末，保留最后一段总结。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右 | 先说工艺和 32 颗传感器，分开交代低温腔与高温炉，再拆功耗并给 10 K 分辨率和转换时间。 | 引 Fig. 7 上下、Fig. 5 左。 〔图表页 p3、p2〕 | 先讲样品和代价，图号服从读者的问题。 |
| P2 · p1右 | 按临界温度分段，比较校准后的共同残差和系统非线性修正后的误差。 | 引 Fig. 4 上、左下、右下，回引 Fig. 1 右上。 〔图表页 p2〕 | 说明校准步骤和固定多项式，最终误差绑定 10–410 K、3σ。 |
| P3 · p1右 | 最低工作温度与相对误差同时对照已发表传感器。 | 引 Fig. 5 右。 〔图表页 p2〕 | 横比突出两项同时成立，首创表述需独立核文献。 |
| P4 · p1右 | 按感温原理并列既有工作，带着误差和功耗回到片上监测。 | 引 Fig. 6。 〔图表页 p2〕 | 文末总结与对照同段，应用为推论。 |

### R19　2025 · Yongqi Hu　级联锁相环噪声与杂散抵消

[A Fractional-N Cascaded PLL Employing the Calibration-free Noise-and-Spur Cancellation Technique](<../assets/library.html#open/A Fractional-N Cascaded PLL Employing the Calibration-Free Noise-and-Spur Cancellation Technique.pdf>)

**电路实测**　无独立节名 · 级联 PLL 测试与文末比较

模拟与混合信号 · 会议论文

上一单元已经解释两条抵消路径和次级振荡器。按样片与对照划为最后一个单元，另标总结段。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右 | 先报工艺、面积与激励噪底，再分级读相噪和开关抵消路径前后，以及杂散、共享电源与残差来源。 | 引 Fig. 5 多面板与 Fig. 4。 〔图表页 p2〕 | 开通后抖动从 619 到 127.8 fs。针对同片对照给数，电源改进另列为设想。 |
| P2 · p1右 | 总结功耗分配、综合指标、校准需求及架构适用性。 | 引 Fig. 6。 〔图表页 p2〕 | 横向比较并列功耗与 FoM，和上一段内部开关试验分工。 |

## IEDM

R37 在一个长段内连续用多幅图完成提取与比较，R29 用小节拆开单元、阵列、物理量与温度。按具体图号回原件。

### R37　2021 · Fenghua Xue　窄带半导体异质结

[Narrow-Band Semiconductor Heterostructures for Efficient Spintronic Memory Device Applications](<../assets/library.html#open/Narrow-Band Semiconductor Heterostructures for Efficient Spintronic Memory Device Applications.pdf>)

**器件表征**　III. Determination of SOT Efficiency of InSb/CdTe With ST-FMR Technique

磁性器件与材料 · 会议论文

第二节由输运给出界面作用强度。本节验证它能否转化为器件量，用同平台对照和文献参照两条线。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2左 | 由集成需求引出磁层、激励和整流信号来源。 | 引 Fig. 10。 〔图表页 p4〕 | 先说明读数与物理量的关系。 |
| P2 · p2左→2右 | 按谱线、拟合、参数和换算得到效率，比较材料，再检查厚度与温度。 | 引 Figs. 11–15，回引 Fig. 9。 〔图表页 p4〕 | 同结构同设备的 Py/Bi₂Te₃ 与 Py/Pt 对照要同文中 β-W 的外部参照分开。 |

### R29　2024 · Puyang Huang　无场翻转 MRAM

[Field-Free Rashba-Type Crystal Torque MRAM with High Efficiency and Thermal Stability](<../assets/library.html#open/Field-Free Rashba-Type Crystal Torque MRAM with High Efficiency and Thermal Stability.pdf>)

**器件表征**　III. Field-Free Switching of CT-MRAM Array

磁性器件与材料 · 会议论文

第二节选出材料通道，本节从能否无场翻转走到阵列一致性、力矩量化和温度窗口。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2左 A | 从膜堆、制造、单元特性逐步推进到无场写入与温度覆盖。 | 引 Figs. 4–8。 〔图表页 p3、p4〕 | 单器件先回答功能和门槛。 |
| P2 · p2左 A | 跨两颗裸片列电阻、TMR 和写电流的分布。 | 引 Fig. 9a–c。 〔图表页 p4〕 | 从一个结果走向阵列离散度，保留统计单位。 |
| P3 · p2左 B | 由力矩示意到等效场的定量提取，再给单位电流下的效率横比。 | 引 Fig. 10、Fig. 11。 〔图表页 p4〕 | 这里的 6–13 倍对应归一化力矩指标。 |
| P4 · p2左→2右 C | 在应用温区检查高温端的磁性、读出和写入概率，再看全区写入阈值。 | 引 Figs. 12–15。 〔图表页 p4〕 | 阈值电流密度另有对照，不能借用上一段的倍数。 |

## INTERMAG

两篇都用两个长段。先给可量化的材料差异，再用不同观测判断机制。

### R23　2023 · Xianzhe Chen　反铁磁矩控制

[Control of spin currents and antiferromagnetic moments via topological surface states for ultralow energy consumption](<../assets/library.html#open/Control of spin currents and antiferromagnetic moments via topological surface states for ultralow energy consumption.pdf>)

**机理辨析**　II. Spin-Orbit Torque Origin of Switching

磁性器件与材料 · 会议短稿

两段无题导入后的 §I 讲检测，§II 讲操控。沿用前册的功能顺序，本处把当时补读的两段作为第三单元，不另造 §III。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2左 | 反向追踪操控过程，用室温阈值与已有体系比较，再看温度和栅压响应。 | 引 Fig. 1(b/d)，与前节 a/c 配读。 〔图表页 p1〕 | 把低阈值和可能的热效应放在同一段处理。 |
| P2 · p2左→2右 | 切换电流极性与外场，比较转动和钉扎的情况。 | 引 Fig. 2(a–c)。 〔图表页 p2〕 | 以能改变结论的控制实验区分解释。 |

### R28　2024 · Puyang Huang　势垒厚度与 VCMA

[Enhancement of Voltage-Controlled Magnetic Anisotropy in Orthogonally-Magnetized CoFeB/MgO/CoFeB](<../assets/library.html#open/Enhancement of Voltage-Controlled Magnetic Anisotropy in Orthogonally-Magnetized CoFeB-MgO-CoFeB.pdf>)

**机理辨析**　III. Results and Discussion

磁性器件与材料 · 会议短稿

第二节明确改变势垒厚度。第三节先找非单调峰值，再追查界面电容的作用。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右→2左 | 从外场响应、能量项到系数提取，验算中间厚度是否优于两侧。 | 引 Fig. 2(a/b)。 〔图表页 p2〕 | 2.6 nm 为 53 fJ/(V·m)，分别比 2 和 3 nm 高 108.7% 与 47.8%，保持参照顺序。 |
| P2 · p2左→2右 | 用电容测量和等效电路区分面积相关项与寄生，再追踪界面项与频率。 | 引 Fig. 2b 和 Fig. 3a/b/d，参 c。 〔图表页 p2〕 | 峰值与机制分两段，第二项观察解释第一项非单调性。 |

## EDTM

R08 依技术对象换题。明确区分温度敏感量与可作参照的稳定量。

### R08　2021 · Zewei Wang　低温 EDA 平台

[Designing EDA-Compatible Cryogenic CMOS Platform for Quantum Computing Applications](<../assets/library.html#open/Designing EDA-Compatible Cryogenic CMOS Platform for Quantum Computing Applications.pdf>)

**器件表征**　BEOL · Resistor, Capacitor, and Interconnects

设计自动化 · 会议论文

未编号。承接 FEOL 的沟道与频率表现，补齐平台所需的无源和互连数据，下一标题才进入 EDA 平台。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右→2左 | 先把对象从 MOSFET 扩到 BEOL，比较金属化和非金属化电阻，转到互连电阻，再写近似不变的电容。 | 引 Fig. 4a/b。原版跨页连续无缩进，按一个论证段读。 〔图表页 p3〕 | 降阻可用于讨论延迟，稳定元件可用于讨论参照。两类量的设计价值不同。 |

## CSTIC

R30 用同一评价口径扫不同工艺量。读第二面板再决定最佳区间。

### R30　2023 · Tongtong Luan　FinFET 寄生电阻优化

[FinFET Source/Drain Parasitic Resistance Optimization by TCAD Simulation](<../assets/library.html#open/FinFet Source-Drain Parasitic Resistance Optimization by TCAD Simulation.pdf>)

**工艺优化**　Analysis and Optimization

器件与建模 · 会议论文 · Xufeng Kou 明列通讯邮箱

第二部分已把寄生电阻分到各区域。这里先统一漏电和评价方向，再依次改变四个工艺量。数值为文中仿真窗口。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2左→2右 | 列出四个旋钮，定义 Cgd0 越小越好和同漏电下饱和电流相对目标值越大越好。 | 无新图。 | 先定共同约束，防止用低电阻替代总性能。 |
| P2 · p2右 Trench depth | 从分阻趋势追溯外延与扩散，再引入电容代价，读出约 56 nm。 | 引 Figure 3(a/b)。 〔图表页 p2〕 | a 解释电阻为何降，b 判断综合最优。 |
| P3 · p2右→3左 Proximity | 先定义距离，再左右对称地解释过近与过远的限制，读 8–8.5 nm。 | 引 Figure 4、4(b)。 〔图表页 p3〕 | 用区间报告两个约束共同允许的解。 |
| P4 · p3左 Spacer thickness | 给材料和扫描范围，先拆电阻变化，再看电容增加，取约 7 nm。 | 引 Figure 5(a/b)。 〔图表页 p3〕 | 原文扩散与浓度因果措辞需复核，迁移权衡写法。 |
| P5 · p3左→3右 Fin width | 缩窄可改善一项性能，同时增加寄生电阻，给 5.1–5.3 nm。 | 引 Figure 6。 〔图表页 p3〕 | 已有统一判据，末段三句即可。 |

## ICSICT

R25 以编号项说明各层，写清输入来自哪里、目标量如何核验。

### R25　2018 · Rusong Weng　供电噪声估计

[Deep Learning for Spatial Supply Noise Estimation in a Processor Chip](<../assets/library.html#open/Deep Learning for Spatial Supply Noise Estimation in a Processor Chip.pdf>)

**自动化建模**　III. How to Build the Deep Neural Network for Supply Noise Estimation?

神经网络与建模 · 会议论文

第二节提出非线性节点关系，第三节按网络各层如何接收、变换与输出量来回答。层号按原文编号另计。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2左 | 先给输入、三个隐藏层、输出的总数。 | 参先前 Fig. 2。 〔图表页 p1〕 | 用一句建立全局次序。 |
| 条1 · p2左 | 传感器数量决定输入维数，读数即输入。 | 承前图。 〔图表页 p1〕 | 把网络规模接回实际测量。 |
| 条2 · p2左→2右 | 定义前两个隐藏层的大小、权重、偏置和激活，逐个解释式中符号。 | 引 Fig. 2，式 (2)–(3)。 〔图表页 p1〕 | 回应上一节的非线性要求。 |
| 条3 · p2右 | 写第三层与前两层的共同点和不同点。 | 无新图。 | 只写差异，避免重复公式。 |
| 条4 · p2右 | 热点数量决定输出大小，估计量对应各热点电压。 | 无新图。 | 对称接回第一条的输入维数。 |
| P2 · p2右 | 列训练目标并解释预测、标签和损失。 | 式 (4)，无新图。 | 明确要最小化的误差。精度对照留在后节。 |

## ISOCC

R01 一段覆盖样片、主要数字和对照表，试验设置与结果共用段落。

### R01　2024 · Jiapei Zheng　3T1C eDRAM

[A 28-nm 10.4-fJ/b Cryogenic embedded DRAM with 3T1C Gain Cell and MBIST at 4-Kelvin](<../assets/library.html#open/A 28-nm 10.4-fJ-b Cryogenic embedded DRAM with 3T1C Gain Cell and MBIST at 4-Kelvin.pdf>)

**电路实测**　III. Experiments and Results

存储与计算 · 会议论文

第二节留下片上自测指令，本节把片外激励与阵列结果接起来，一段完成短稿的测量与比较。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2左→2右 | 交代 28 nm 样片和室温 FPGA，再按静态、动态、读写和保持时间逐项读，末尾接前作表和芯片。 | 引 Fig. 3、Table I、Fig. 4。 〔图表页 p2〕 | 静态功耗从 4.02 到 0.49 μW，动态项温度依赖弱。读写能量分报，避免把静态收益套给动态。 |

## ICTA

R11 是受邀稿。先器件级振荡器，再整环。两种温区范围随被测对象分别声明。

### R11　2023 · Haoyuan Gao　低温数字锁相环

[INVITED PAPER: A 4.5-5.4GHz Digital Bang-Bang PLL for Cryogenic Applications](<../assets/library.html#open/INVITED PAPER A 4.5-5.4GHz Digital Bang-Bang PLL for Cryogenic Applications.pdf>)

**电路实测**　III. Measurement Result

模拟与混合信号 · 会议受邀稿

第二节从环路到振荡器。本节逆向验证，先测振荡器再回整机。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 | 工艺、面积、冷台、激励源和相噪仪。 | 引 Fig. 6、Fig. 7。 〔图表页 p3〕 | 建立测试边界。 |
| P2 · p3左 | 先展示 77 K 谱，再比 300、77、4.2 K 的相噪、拐角和 FoM。 | 引 Fig. 8、Fig. 9、Table I。 〔图表页 p3〕 | 既给自身最差的低温点，又按该点对照既有振荡器。 |
| P3 · p3右 | 回到整环的功耗、抖动、模型预测和杂散。结束时补上温扫时电源与环路设置不变。 | 引 Fig. 10、Fig. 11、Table II。图题与整环语境对应，首句 VCO 措辞需核。 〔图表页 p4〕 | 386 到 295 fs 对应 300 至 77 K，整环结果不延伸至 4.2 K。 |

## PEAC

R26 把同一原型的比较条件放在主图前，之后再解释损耗贡献。

### R26　2026 · Zeyu Wu　低温平面电感

[Design and Evaluation of Air-Coupled Planar Inductors for Cryogenic Voltage Regulators](<../assets/library.html#open/Design and Evaluation of Air-Coupled Planar Inductors for Cryogenic Voltage Regulators.pdf>)

**电路实测**　III. Experimental Results

电能变换 · 会议论文

第二节先在设计约束内选择电感。本节将它装入原型，固定硬件切换温度，效率主图之后拆损耗。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p4右 | 说明四相原型、工作频率和并联器件。 | 引 Table II。 〔图表页 p5〕 | 列出实际系统，整体效率包含其他部件的变化。 |
| P2 · p4右 | 用顶视和侧视给出占地、高度和 PCB 集成方式。 | 引 Fig. 6。 〔图表页 p5〕 | 低剖面靠厚度和面积证明。 |
| P3 · p4右→5左 | 交代 77 K 装置，室温保留原型、仪器和连接，仅去除浸没。 | 引 Fig. 7。 〔图表页 p5〕 | 先把两温度可比的条件写全。 |
| P4 · p5左→5右 | 比较驱动与稳态开关波形，解释传播时延差异。 | 引 Fig. 8(a/b)。 〔图表页 p5〕 | 先证明能稳定工作，下一段才比较效率。 |
| P5 · p5右→6左 | 固定 1.2 MHz 读效率曲线，两温度各报拟合峰值、对应负载和最大已测电流。 | 引 Fig. 9。 〔图表页 p6〕 | 73.91% 至 85.19% 为 11.28 个百分点，峰值电流不同。测试上限与物理极限分开。 |
| P6 · p6左 | 固定 60 A 拆估算损耗，把未解释项单列，再指出绕组贡献。 | 引 Fig. 10，损耗为估算。 〔图表页 p6〕 | 同负载归因和不同负载取峰值分开写。 |

## APCCAS

R21 以评价标准、平台、同条件资源对照和样本结果组织段落。

### R21　2024 · Zirui Wang　随机数发生器后处理

[A Lightweight Post-Processing Method for Voltage-Controlled MTJ based True Random Number Generator](<../assets/library.html#open/A Lightweight Post-Processing Method for Voltage-Controlled MTJ based True Random Number Generator.pdf>)

**方法与评估**　III. Non-Cryptographic Hash Function Based Post-Processing Method

存储与计算 · 会议论文

第二节说明器件输出的统计现象。本节从评价目标走到实现和实物验证，阅读重点为论文如何组织证据、区分样本与资源比较。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 | 先提出质量和能效两个目标，预告方法、仿真和测试。 | 无新图。 | 让后面两类评价都有明确任务。 |
| P2 · p2右 A | 定义所用方法类别与输出需求。 | 无新图。 | 建立共用术语。 |
| P3 · p2右→3左 A | 总览流程与组成。 | 引 Fig. 4(a)。 〔图表页 p3〕 | 先用总图建立阅读顺序。 |
| P4 · p3左 A | 展开第一子图，解释局部设计的目的。 | 引 Fig. 4(b)。 〔图表页 p3〕 | 说明前面哪一项要求由这一部分承担。 |
| P5 · p3左 A | 用补充关系引出另一子图。 | 引 Fig. 4(c)。 〔图表页 p3〕 | 结构解释结束，效果交给评估。 |
| P6 · p3左 B | 定义观测统计量及判读方向。 | 无新图。 | 比较之前声明判据。 |
| P7 · p3左→3右 B | 解释为什么选这些参考方法及统计表示。 | 参 Fig. 5。 〔图表页 p3〕 | 对照依据和实测结论分段。 |
| P8 · p3右 B | 并列读多种方案的统计分布。 | 引 Fig. 5(a–c)。 〔图表页 p3〕 | 从整体分布而非单点给判断。 |
| P9 · p3右 B | 定义后续测试数据的两种变化及其量度。 | 无新图。 | 固定横轴含义。 |
| P10 · p3右→4左 B | 依同一顺序解读两项测试。 | 引 Fig. 6(a/b)。 〔图表页 p4〕 | 分别说明两种输入条件下证据覆盖到哪。 |
| P11 · p4左 C | 固定工艺与实现流程，再比较资源、速度与综合量。 | 引 Table I。 〔图表页 p4〕 | 这里是后仿，综合分数需同口径。 |
| P12 · p4右 C | 从实现转到实物平台、采集及测试流程。 | 引 Fig. 7(a/b)。 〔图表页 p4〕 | 用实物说明样本来源。 |
| P13 · p4右 C | 对照处理前后的实测数据表。 | 引 Table II。 〔图表页 p4〕 | 结论限于列出的统计测试。 |

## DRC

R34 正文只有引言和结果两个标题。按 Results 后半的比较功能补读。

### R34　2018 · Qiming Shao　室温电荷自旋转换

[Large Room Temperature Charge-to-Spin Conversion Efficiency in Topological Insulator/CoFeB bilayers](<../assets/library.html#open/Large Room Temperature Charge-to-Spin Conversion Efficiency in Topological Insulator-CoFeB bilayers.pdf>)

**短稿合并**　无独立第三节 · Results 后半的比较与收束

磁性器件与材料 · 会议论文

原文 Introduction 后仅 Results，随后是参考文献。此处复读第二部分 P2–P3，标“补”，不计为新增第三节。通栏按换题及短行定位。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p1通栏 | 接上同一参照样品的两种测法，按材料比较磁性与输运，检查热电干扰，再按电流分配区分双层与单层效率。 | 引 Figs. 3–6、Table I。参前一段 Figs. 1–2 的测法对照。 〔图表页 p2〕 | 同一批数据换分母后，必须给出相应物理对象再横比。 |
| 补2 · p1通栏 | 把测得的转换效率与已有翻转工作结合，指向潜在用途。 | 无新图，引用前作。 | 写清本次证明的是效率，应用是延伸。 |

## SIECPC

R38 形貌组图回答工艺窗口，光谱回答功能可行性。

### R38　2011 · Guan Huang　硅上选择性生长

[Selectively-grown III-V Compound Semiconductor Nano/Micro Structures on Silicon for Optoelectronics Applications](<../assets/library.html#open/Selectively-grown III-V compound semiconductor nano-micro structures on silicon for optoelectronics applications.pdf>)

**工艺优化**　III. Results and Discussion

器件与建模 · 会议论文

第二节给出生长流程、形貌和光学测法，本节先决定温度与晶面，再看所制结构的光学功能。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2左 A | 解释温度影响扩散、吸附和脱附等竞争过程。 | 无新图。 | 先说明为何扫温。 |
| P2 · p2左→2右 A | 同一晶向比较不同温度下的孔内生长和掩膜残留。 | 引 Figure 2，重点 b/c。 〔图表页 p2〕 | 将成核与选择性分开读，630 °C 的结论依附文中条件。 |
| P3 · p2右→3左 A | 追踪晶面形成和侧向演变，对读其他基底与孔径。 | 引 Figure 3。 〔图表页 p3〕 | 为形貌差别给机制及可比条件。 |
| P4 · p3左 A | 切到另一晶向，指出相同的温度规律和不同的主导面。 | 引 Figure 4。 〔图表页 p3〕 | 新增对照只写不变项和变化项。 |
| P5 · p3左→3右 B | 从集成发光的难点提出覆盖结构。 | 无新图。 | 从形貌转向功能的过渡段。 |
| P6 · p3右 B | 沿沉积顺序交代底层、量子点与覆盖层。 | 无新图。 | 说明如何形成待验证的限域条件。 |
| P7 · p3右 B | 先写光致发光测试条件，后读光谱和应用可能性。 | 引 Figure 5。 〔图表页 p3〕 | 以光学信号限定可行性，系统应用留作前景。 |
