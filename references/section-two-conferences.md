# 引言后第一个研究单元　会议 · 21 篇

[按文章类型选结构](section-two.md) · [重点图文对读](section-two-focus.md) · [逐句写法](sentence-style.md) · [期刊篇](section-two-journals.md) · [原件与版本](corpus.md)

P 按 PDF 自然段定位。编号条目、操作模式和补读单独标出。表中“引”指本段原文直接点名，“承”沿用前面已引图，“参”是便于理解的配读建议。页码从本机 PDF 第 1 页起，表示正文所在页，图可排在别页。最后一栏结合实例给出学习判断。英文节名统一大小写与断词，个别明显拼写按正文还原。

ISCAS R03、R18、R10、R31　/　MWSCAS R17、R35　/　CICC R02、R19　/　IEDM R37、R29　/　INTERMAG R23、R28　/　EDTM R08　/　CSTIC R30　/　ICSICT R25　/　ISOCC R01　/　ICTA R11　/　PEAC R26　/　APCCAS R21　/　DRC R34　/　SIECPC R38

## ISCAS

R03 和 R10 先建立设计数据库。R18 和 R31 则先把一个关键单元说透，再回到系统。

### R03　2022 · Yongqi Hu　低温 DAC

[Cryo-CMOS Model-Enabled 8-Bit Current Steering DAC Design for Quantum Computing](<../assets/library.html#open/Cryo-CMOS Model-Enabled 8-Bit Current Steering DAC Design for Quantum Computing.pdf>)

**建模与流程**　II. Cryogenic CMOS Device Characterizations and Compact Model Validation

模拟与混合信号 · 会议论文

一段把器件依据交给下节 DAC。模型平台在本文承担工具角色。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右→2左 | 从 40LP 多尺寸器件出发，说明几何修正、统计和后端量如何纳入模型。用 1501 级环振检查综合效果，末句回到 DAC。 | 引 Fig. 2 转移特性与 Fig. 3 环振后仿和流片对照。 | 以器件和电路两种尺度建立可信度。环振误差不能代替 DAC 的线性与功耗证据，覆盖温区按展示数据写。 |

### R18　2024 · Renhe Chen　异步 SAR ADC

[A 12-bit 75 MS/s Asynchronous SAR ADC with Gain-Boosting Dynamic Comparator](<../assets/library.html#open/A 12-bit 75 MS-s Asynchronous SAR ADC with Gain-Boosting Dynamic Comparator.pdf>)

**电路与架构**　II. Gain Boosting Comparator

模拟与混合信号 · 会议论文

正文图像逐栏判读。先走传统比较器，再由增益表达式选改动。表格提供两种公平比较。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右 | 从传统两级比较器的复位、输入放大到再生触发，跟踪内部两节点。 | 引 Fig. 2a。 | 先固定前级、后级和触发时刻，后面才有可对照的改动。 |
| P2 · p2左 | 写出前置放大增益，逐项定义积分时间、内部电容、阈值及差模和共模跨导。 | 式 (1)，无新图。 | 把“要提高增益”分成两个可动的量。 |
| P3 · p2左→右 | 解释如何延长积分并提高差分电流，标出新晶体管、交叉耦合和关断支路，再说明静态电流风险。 | 引 Fig. 2b，与 2a 看同一前级。红框突出关断，蓝框为校准。 | 改动与补救放在同一段，读者可沿触发顺序核对。 |
| P4 · p2右 | 固定第二级，分别比较近等功耗下的噪声与等噪声下的功耗。 | 引 Table I，按 Conventional、same power、same noise 三列读。 | 表列为仿真。第二组以表头与数值为准，正文把控制量写得不一致。两项收益不能合成同一工况。 |

### R10　2026 · Yumeng Yuan　低温 VLSI 流程

[Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing](<../assets/library.html#open/Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing.pdf>)

**建模与流程**　II. Cryo-VLSI Design Flow and Database

设计自动化 · 会议论文 · Chang He 署名

先完整走一次已有流程，再分 FEOL 与 BEOL 给输入依据。下节才比较标准单元。原题的 DEGIAN 按上下文读作 Design。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右 | 先交代常规 VLSI 从数据库、逻辑、物理实现到验证的分工，再指出哪一层输入随温度改变。 | 无图，引用常规流程。 | 保留成熟步骤，只圈出必须改的部分，避免把整套 EDA 写成新发明。 |
| P2 · p1右 | 从多温多尺寸模型到 SPICE、单元、网表，再经低温 RC 文件、布线和寄生提取走到时序检查与回改。 | 引 Fig. 1。沿数据库进入逻辑与物理设计的两条路径读，末尾看验证回路。 | 接口让人看见哪些产物能被现有工具直接使用。接下来分别验证两条路径的输入。 |
| P3 · p2左 A | 指出原模型在低温遗漏的效应，明示沿用前作的建模步骤。在 28 nm 上核对 10–298 K 的器件曲线与尺寸覆盖。 | 引 Fig. 2a/b 的两种极性实测与模型叠图，2c/d 给对应尺寸的 RMS。 | 从代表曲线推进到整组尺寸，原文所报低于 10% 限于覆盖的器件，后文使用的库才有依据。 |
| P4 · p2左→右 B | 补互连电阻、结电容和 MOM 电容。逐一说明随温度下降、改变及基本稳定的量，再写回 RC 文件。 | 引 Fig. 3a 金属层温扫、3b 两类电容。 | 把需更新项和可近似保留项放在一起，读者能复核为什么要改布线输入。器件趋势与处理器级收益分开验证。 |

### R31　2026 · Tianhao Chen　全并行 Ising 机

[Fully Parallel Ising Machine with MRAM based p-bit Probabilistic Simulated Annealing](<../assets/library.html#open/Fully Parallel Ising Machine with MRAM based p-bit Probabilistic Simulated Annealing.pdf>)

**电路与架构**　II. VCMA-MTJ Based Probabilistic Bit

存储与计算 · 会议论文

先解释器件到数字接口，再交代接口怎样减少实现负担。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右 | 从器件的统计响应走到模拟读出、放大及数字采样。 | 引 Fig. 2a，沿信号方向读。 | 解释物理信号怎样变成下一层可用的输出。 |
| P2 · p1右→2左 | 对照制成器件和行为模型的概率曲线，解释互补区域及所需偏置数量变化。 | 引 Fig. 2b 曲线、圈注和插图。 | 让电路实现的节省对应到曲线中的特定关系。系统层效果仍由后文检验。 |

## MWSCAS

R17 让模型支撑放大器设计，R35 让测量支撑模型。先问下一节需要什么输入，再分配篇幅。

### R17　2026 · Yiyao Zhu　低温宽带放大器

[A 1.08 mW 0.1 MHz–2.5 GHz Wideband Cryogenic SiGe LNA With 1.54–6 K Noise Temperature for SNSPD Readout](<../assets/library.html#open/A 1.08 mW 0.1 MHz-2.5 GHz Wideband Cryogenic SiGe LNA With 1.54-6 K Noise Temperature for SNSPD Readout.pdf>)

**测试与数据**　II. Cryogenic Device Characteristics and Modeling

传感与读出 · 会议论文 · Xufeng Kou 明列通讯邮箱

从真实输入推前端约束，再以器件实测和模型给设计依据。放大器结构在 §III。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右→2左 A | 沿信号链解释光子触发、电流重分配和窄脉冲，由幅值与前沿逐项推出带宽、增益、噪声、阻抗与冷量要求。 | 引 Fig. 1。从探测器等效元件跟到低温前端、室温采集。 | 把每项指标绑定一个失真或噪声来源，规格具有工程理由。 |
| P2 · p2左→右 B | 说明常规模型温区有限。比较 300 K 和 4 K SiGe HBT 输出曲线、拐点和相同电流条件下的跨导预期，推到低电流偏置。 | 引 Fig. 2a/b 同器件两温实测，配电流关系式。 | 从曲线提出降低偏置的可能性，公式估计和实测电流变化分开写。 |
| P3 · p2右 B | 在 HiCUM 中更新迁移率、饱和、非线性与寄生项，说明与实测的一致性，交给低噪声放大器设计。 | 无新引。Fig. 2 是实测曲线，Fig. 3 属下节。 | 若新稿主张模型更准，应另给旧版与新版误差。此处模型承担设计输入。 |

### R35　2026 · Chang He　物理引导解耦网络提参

[Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling](<../assets/library.html#open/Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling.pdf>)

**测试与数据**　II. Testkey for Cryo-CMOS Characterizations

神经网络与建模 · 会议论文 · Chang He 署名

引言承诺自动提参。本节先证明数据怎样成批获得、配对偏差怎样受控，网络到 §III 才登场。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右→2左 | 由规模要求引出 180 nm 测试芯片。沿 FPGA、片上译码、传输门、共享总线解释寻址。再缩至失配对，栅、源、体共用地址，漏端分选，顺序读电流。 | 引 Fig. 2。先沿地址线找被选器件，再看一对晶体管哪些端子共用、哪个端子分开。参 Fig. 1a 的全流程入口。 | 同一结构有两重作用。寻址方便遍历，成对布线减少不对称引入的系统偏差。结构图支持这两项设计意图，排除全部残差仍需重复测量。 |
| P2 · p2左 | 从片内连接切到实物，写芯片在低温腔、仪器在室温，自动取得转移和输出特性，末句把数据库交给建模。 | 无新引。参 Fig. 2 的温区边界和 Fig. 1b 的仪器链。 | 用两类实际输出结束测试段，读者知道后文拿什么标定。若要主张节时，另给同样本和合格线下的采集、干预及总耗时。 |

## CICC

两篇均在首段后直接按图讲解，原理与实现连写。下表用内容变化划界，正式稿是否分节服从当届模板。

### R02　2025 · Xingyu Qi　深低温温度传感器

[A PMOS-Based Deep Cryogenic CMOS Temperature Sensor Achieving a Range from 10K to 410K with a Relative Inaccuracy of 0.5% (3σ)](<../assets/library.html#open/A PMOS-Based Deep Cryogenic CMOS Temperature Sensor Achieving a Range from 10K to 410K with a Relative Inaccuracy of 0.5- -3--.pdf>)

**电路与架构**　无独立节名 · 感温原理与读出实现

传感与读出 · 会议论文

CICC 连续正文。按首段之后的三段合读，从 Fig. 2 起到报告芯片面积的测量段之前。名称为阅读提示。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1左 | 固定漏源电压，在三个相邻栅偏置下读电流，说明小间隔的近似前提，由电流比得到与阈值相关的量。 | 引 Fig. 2 上部的三偏置、下部的温度映射。 | 先把不想测的迁移率影响压低，再留下与温度相关的量。近似条件不可删。 |
| P2 · p1左→右 | 顺着电流、积分电压、时间间隔、计数、串行输出写信号转换。 | 引 Fig. 3 上部电路。 | 每个模块只交代输入怎样变成下一步能用的量。 |
| P3 · p1右 | 用复位、积分、阈值穿越和计数时序说明三次读数如何组合，点明片外运算及抵消的公共项。 | 引 Fig. 3 下部时序，参照上部同名节点。 | 回扣第一段的电流比，下一段才给芯片和测温结果。 |

### R19　2025 · Yongqi Hu　级联锁相环噪声与杂散抵消

[A Fractional-N Cascaded PLL Employing the Calibration-free Noise-and-Spur Cancellation Technique](<../assets/library.html#open/A Fractional-N Cascaded PLL Employing the Calibration-Free Noise-and-Spur Cancellation Technique.pdf>)

**电路与架构**　无独立节名 · 抵消原理与电路实现

模拟与混合信号 · 会议论文

CICC 首段后至制成芯片与测量之前，共两段。第二段内含多层动作，不按图数拆段。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1左 | 先沿原理框图解释噪声怎样被取出、补偿和合并，再指出分频引入折叠，提出多相过采样。 | 引 Fig. 1 上部路径和 Fig. 2 上下两组频谱。 | 先画第一版仍有的缺陷，读者能看到为何需要第二次改变。 |
| P2 · p1左→右 | 从频率和边沿数推到两路重定时、合并与增益匹配，补复位以改善容差。首级噪声受控后再处理次级振荡器。 | 引 Fig. 3 的架构和时序、Fig. 4 的振荡器。 | 用边沿逐个对应解释免额外增益补偿，最后转到新的主导噪声源。与 R15 对读可见会议稿怎样合并原理与实现。 |

## IEDM

短段可连续引用多张文后图。R37 从材料证据走到参数，R29 从近邻结构走到跨材料对比。

### R37　2021 · Fenghua Xue　窄带半导体异质结

[Narrow-Band Semiconductor Heterostructures for Efficient Spintronic Memory Device Applications](<../assets/library.html#open/Narrow-Band Semiconductor Heterostructures for Efficient Spintronic Memory Device Applications.pdf>)

**测试与数据**　II. Electrical Characterizations of InSb/CdTe

磁性器件与材料 · 会议论文

从晶格与材料质量走到输运、栅控和可比较的物理参数。图在文后集中排版。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右 A | 交代晶格匹配、外延与结构质量，再给晶圆及器件实现。 | 引 Figs. 2–4，从匹配图读到截面、衍射和器件。 | 把材料选择的理由接到真实样品质量。 |
| P2 · p1右 A | 以高场振荡与霍尔量化支持输运性质，再由能带解释界面通道和栅控。 | 引 Fig. 5 输运、6 能带、7 转移特性。 | 观察、解释和功能各有落点，避免只列高迁移率。 |
| P3 · p1右→2左 B | 在低场区用弱反局域化拟合 Rashba 系数，按相同提取方法对比其他体系，提出器件应用理由。 | 引 Fig. 8 拟合与 Fig. 9 横向比较。 | 先统一参数提取口径，再谈幅度和可调范围，下一节才量化力矩。 |

### R29　2024 · Puyang Huang　无场翻转 MRAM

[Field-Free Rashba-Type Crystal Torque MRAM with High Efficiency and Thermal Stability](<../assets/library.html#open/Field-Free Rashba-Type Crystal Torque MRAM with High Efficiency and Thermal Stability.pdf>)

**测试与数据**　II. Rashba-Type SOC Characterizations of AlInSb/InSb/CdTe QW Heterostructures

磁性器件与材料 · 会议论文

先证明材料通道值得用于阵列，再进 §III。原题 CHARACTERIZAITONS 在此按词义规范。图集中在 p3。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右 | 交代结构与界面动机，由二次谐波霍尔量和高场拟合得到效率，先比去掉一层的近邻体系，再看更广的材料。 | 引 Fig. 1a/b、式 (1)、Fig. 2。 | 近邻对照解释改变结构的意义，材料横比给领域坐标。所引旧样品需注明来源。 |
| P2 · p1右 | 换一个角度依赖的观测，讨论对称性、非互易系数和温度表现，落到通道选择。 | 引 Fig. 3a 角度特征、3b 比较。 | 用另一种证据支撑物理解释。阵列写入成效不能由材料系数代替。 |

## INTERMAG

R23 保留两种定位方式。R28 只在实验段交代足以支持厚度比较的条件。

### R23　2023 · Xianzhe Chen　反铁磁矩控制

[Control of spin currents and antiferromagnetic moments via topological surface states for ultralow energy consumption](<../assets/library.html#open/Control of spin currents and antiferromagnetic moments via topological surface states for ultralow energy consumption.pdf>)

**测试与数据**　I. Rashba-Edelstein Magnetoresistance

磁性器件与材料 · 会议短稿

无 Introduction 标题，两个导入段之后的 §I 是第一个研究单元。为兼顾按编号查找，另读 §II，以下“补”两行单列。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1左→右 §I | 从双层样品和两个互逆过程入手，先讲磁矩改变自旋流反射，再用成分窗口和栅压依赖讨论费米能级的作用。 | 引 Fig. 1 总览、1a 检测示意、1c 成分响应。 | 一幅图分两条路线，本段解释检测，反向操控留给 §II。 |
| 补1 · p2左 补§II | 由另一方向的操控给出室温阈值、文献对手与功耗，结合温度和栅压判断机制。 | 引 Fig. 1b、1d。 | 在同一组图中成对安排原理与指标。文献差值标明参照体系。 |
| 补2 · p2左→右 补§II | 用相反极性和不同磁场辨别竞争解释，说明哪些条件能转动、哪些已钉扎。 | 引 Fig. 2a–c。 | 将排除其他原因所需的对照紧接在优势后面。 |

### R28　2024 · Puyang Huang　势垒厚度与 VCMA

[Enhancement of Voltage-Controlled Magnetic Anisotropy in Orthogonally-Magnetized CoFeB/MgO/CoFeB](<../assets/library.html#open/Enhancement of Voltage-Controlled Magnetic Anisotropy in Orthogonally-Magnetized CoFeB-MgO-CoFeB.pdf>)

**工艺与结构**　II. Experiment

磁性器件与材料 · 会议短稿

单段只交代能解释下一节厚度比较的制样条件。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右 | 给基底、堆栈、两磁层功能、可变的 MgO 厚度和退火条件，再检查势垒与界面。 | 引 Fig. 1 层序及截面 HRTEM。 | 把要改变的厚度和其余固定条件放在一起。结构可信度在此建立，系数变化留给 §III。 |

## EDTM

按 FEOL、BEOL 等实际同级题头分段。正文与文末图需要来回对照。

### R08　2021 · Zewei Wang　低温 EDA 平台

[Designing EDA-Compatible Cryogenic CMOS Platform for Quantum Computing Applications](<../assets/library.html#open/Designing EDA-Compatible Cryogenic CMOS Platform for Quantum Computing Applications.pdf>)

**建模与流程**　FEOL · nano-scale MOSFET devices

设计自动化 · 会议论文

以引言后的第一个同级标题为界。后面的 BEOL 和设计平台各自独立。图集中排在 p3。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1左 | 先用代表 NMOS 的转移曲线说明低温工作和开关特性。 | 引 Fig. 1 两种极性转移曲线。 | 从已有观察切入，把量化重点留给尺寸差异。 |
| P2 · p1左→右 | 从冻析、耗尽区和有效几何变化解释阈值项，再加体偏相关项。 | 引 Fig. 2a/b，分别连到几何与体偏表达式。 | 让每处修正都有能分辨它的扫描条件。 |
| P3 · p1右 | 从沟道长度影响迁移率，写到截止频率及另一极性的适用性。 | 引 Fig. 3a 迁移率和 3b 截止频率。 | 把器件参数传到高频用途，下一标题切换到后端元件。 |

## CSTIC

先核对提取方法有没有改变总量，再论证为什么关注某个分量。

### R30　2023 · Tongtong Luan　FinFET 寄生电阻优化

[FinFET Source/Drain Parasitic Resistance Optimization by TCAD Simulation](<../assets/library.html#open/FinFet Source-Drain Parasitic Resistance Optimization by TCAD Simulation.pdf>)

**建模与流程**　Method

器件与建模 · 会议论文 · Xufeng Kou 明列通讯邮箱

按总量分解、方法核对、优化对象选择展开。后面的 Analysis and Optimization 才开始扫描结构。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右 | 给 N 型 FinFET 的 TCAD 结构，把总电阻分到沟道及源漏，再把源漏分为间隔层下、外延区和接触。交代固定参考、积分求取和相减所得各项。 | 引 Fig. 1 掺杂剖面和电阻分区，配式 (1)–(2)。 | 物理位置和符号一一对应，读者能分清测量参考值与仿真提取值。 |
| P2 · p1右→2左 | 以传统外推法为参照，核查积分法所得总寄生及各项随偏置的趋势。 | 引 Fig. 2，主要读 2a 中总量和各分量曲线。 | 先证两法总量接近，新增价值在可分解定位，准确率领先还缺独立真值。 |
| P3 · p2左 | 从寄生占总电阻近半推进到间隔层下分量占比，选定后文优化对象。 | 引 Fig. 2b 分解图。 | 用组成比例决定研究优先级，下一节再看直流和交流是否同向。 |

## ICSICT

第二节负责定义建模对象和旧近似的缺口，后面才选网络。

### R25　2018 · Rusong Weng　供电噪声估计

[Deep Learning for Spatial Supply Noise Estimation in a Processor Chip](<../assets/library.html#open/Deep Learning for Spatial Supply Noise Estimation in a Processor Chip.pdf>)

**建模与流程**　II. The PDN With Nonlinear Circuit Loads

神经网络与建模 · 会议论文

先定义要建模的相关性。网络细节从 §III 开始。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右→2左 | 从线性供电网络分离出接入节点的非线性负载，指出用分段线性电流源近似会遗漏什么。 | 引 Fig. 3a–c，沿网络、负载、传统替代模型读。 | 在同一个接口上比较原对象与近似，明确误差可能从哪里进入。 |
| P2 · p2左 | 采用已有幂律负载模型，说明参数由什么仿真取得及非线性范围。 | 引 Fig. 3d，配式 (1)。 | 用物理关系支撑模型需求，幂律本身来自前人。 |
| P3 · p2左 | 从负载的非线性推出不同节点电压相关性也需非线性描述。 | 无新图，承式 (1)。 | 先给方法应具备的能力，特定网络的收益须另作比较。 |

## ISOCC

列出单元、宏和测试三层，让读者能从电路一路跟到怎么验证。

### R01　2024 · Jiapei Zheng　3T1C eDRAM

[A 28-nm 10.4-fJ/b Cryogenic embedded DRAM with 3T1C Gain Cell and MBIST at 4-Kelvin](<../assets/library.html#open/A 28-nm 10.4-fJ-b Cryogenic embedded DRAM with 3T1C Gain Cell and MBIST at 4-Kelvin.pdf>)

**电路与架构**　II. Proposed Design

存储与计算 · 会议论文

按单元、宏、测试从小到大。测量图即使排在本节旁边，也要按首次解释它的文字归属。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右 A | 从写入和读出器件讲到夹层 MOM 电容及单电源下的阈值损失。 | 引 Fig. 1a 电路、1b 版图。 | 解释附加电容如何存电荷、有限摆幅怎样影响能量。版图回答能否放下。 |
| P2 · p1右 B | 把宏分为阵列、译码、时钟、预充和读写五块。 | 引 Fig. 2 宏结构。 | 按信号路径介绍模块，避免重复单元图。 |
| P3 · p1右→2左 B | 按待机、写、读追踪字线、位线和存储节点，止于参考判决。 | 无新引，参 Fig. 2。 | 把静态模块转成工作顺序，读者能指出保持时间从何时算起。 |
| P4 · p2左 C | 用片上指令组织全带宽测试，错误快照支持复查，空闲指令控制延迟。 | 无直接图号。参 Fig. 2 的测试部分，Fig. 3 是后文测试结果。 | 少传输指令与实际读写带宽分开说，末句交给保持时间验证。 |

## ICTA

受邀稿在同节压缩模型、框图、时序和关键实现。

### R11　2023 · Haoyuan Gao　低温数字锁相环

[INVITED PAPER: A 4.5-5.4GHz Digital Bang-Bang PLL for Cryogenic Applications](<../assets/library.html#open/INVITED PAPER A 4.5-5.4GHz Digital Bang-Bang PLL for Cryogenic Applications.pdf>)

**电路与架构**　II. Circuit Modeling and Implementation

模拟与混合信号 · 会议受邀稿

从设计依据走到锁相过程，再针对低温噪声单独处理振荡器。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1左 | 用多温多尺寸模型支撑标准单元功耗和时序表征。 | 引 Fig. 1a–f，器件指标接到单元仿真。 | 先交代低温时序判断的来源。 |
| P2 · p1左 | 在总框图里分清综合和定制模块，指出关键路径依据重新表征的库检查。 | 引 Fig. 2。 | 限定本次设计改动的范围。 |
| P3 · p1右 | 沿分频、计数和采样追踪频率锁定，说明附加延时避免死区且受参考周期约束。 | 引 Fig. 3 的时序，参 Fig. 2 的节点。 | 给出延时有用而不过大的理由。 |
| P4 · p2左 | 解释获取与锁定状态为何用不同判决方式，权衡噪声、失配、分辨率与锁定时间。 | 引 Fig. 4 编码与判决示意。 | 让模式切换有具体触发条件和代价。 |
| P5 · p2左→右 | 用共模谐振缓解低温闪烁噪声问题，再给电容阵列和品质因数的实现取舍。 | 引 Fig. 5 谐振网络与仿真噪声曲线。 | 文中拐角变化属电路仿真，整机测量另节验证。 |

## PEAC

可行约束、选择偏好和最终对照分开，更容易看出设计取舍。

### R26　2026 · Zeyu Wu　低温平面电感

[Design and Evaluation of Air-Coupled Planar Inductors for Cryogenic Voltage Regulators](<../assets/library.html#open/Design and Evaluation of Air-Coupled Planar Inductors for Cryogenic Voltage Regulators.pdf>)

**原理与取舍**　II. Planar Air-Coupled Inductor Design

电能变换 · 会议论文

先定义可行条件，再选择设计点。最后一段用两条分别匹配的基线交代取舍。实验从 §III 开始。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2左 | 从四相电路拆成两个两相耦合单元，说明相位安排。 | 引 Fig. 1。 | 先说明单元服务的系统。 |
| P2 · p2左 | 沿绕组、铜层和串并关系解释反向耦合。 | 引 Fig. 2a/b 结构和截面。 | 让绕组方向、分层与真实连接可核对。 |
| P3 · p2左 | 分别解释回路面积、重叠、导体宽度怎样影响自感、互感和电阻。 | 承 Fig. 2。 | 从几何图选出有冲突的优化量。 |
| P4 · p2左 | 用 PCB 占地固定两项尺寸，再由几何关系消去重叠量。 | 式 (1)，参 Fig. 2。 | 说明为何最后只扫描两个自由度。 |
| P5 · p2左→右 | 定义瞬态与稳态等效电感，分别关联电流响应与纹波。 | 式 (2)–(3)。 | 让器件参数对应到使用者关心的两个后果。 |
| P6 · p2右→3左 | 给三维有限元提取并比较两温结果，电感近似不变，绕组电阻明显改变。 | 引 Fig. 3a–c。 | 先展示冲突，再引出多目标选择。 |
| P7 · p3左→右 | 定义几何样本及两温均满足稳态电感下限的可行集合。 | 式 (4)，无新图。 | 同一实物必须跨温可用，先筛硬约束。 |
| P8 · p3右 | 保留不牺牲另一目标就无法继续改善的样本。 | 无图，引用 Pareto 选择方法。 | 让后文的归一化有明确参照集合。 |
| P9 · p3右 | 对两种不同单位的量，在各温度的前沿上分别归一化。 | 式 (5)–(6)。 | 消除量纲差别，跨温分数不能读作绝对改善率。 |
| P10 · p3右 | 给等权距离与较小值的含义。 | 式 (7)。 | 选择偏好显式化，等权是本稿选择。 |
| P11 · p3右 | 解释插值、共同可行区和边界，区分进入目标函数的量与只负责筛选的量。 | 引 Fig. 4 的室温和 77 K 两张图。 | 先教读者看懂哪些点可以比较。 |
| P12 · p3右→4左 | 两张图最低采样点落在同一几何，报告选定值和反推的重叠长度。 | 承 Fig. 4，引 Table I 两温参数。 | 给出可制作的尺寸，限定在已采样范围。 |
| P13 · p4左 | 用 77 K 参数，在理想变换器中分别匹配瞬态与稳态电感。 | 引 Fig. 5 三组波形、Table I。 | 与 26.72 nH 比等理想斜率下的纹波，与 37.64 nH 比等纹波下的瞬态电感。两种优势分句，明确是仿真。 |

## APCCAS

先交代组成与器件观测，段末才给后面的处理需求。

### R21　2024 · Zirui Wang　随机数发生器后处理

[A Lightweight Post-Processing Method for Voltage-Controlled MTJ based True Random Number Generator](<../assets/library.html#open/A Lightweight Post-Processing Method for Voltage-Controlled MTJ based True Random Number Generator.pdf>)

**测试与数据**　II. VC-MTJ Based True Random Number Generator

存储与计算 · 会议论文

本节从系统任务收窄到器件统计，再把尚待处理的观测交给下一节。只学习图文论证顺序。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右→2左 | 先给系统分工，再指出本节讨论的数据来源。 | 引 Fig. 1 总框图。 | 限定器件段的职责，后处理留到下一节。 |
| P2 · p2左 | 沿状态变化交代观测量由何而来。 | 引 Fig. 2a 的示意与 2b 的响应。 | 用过程示意帮助理解后面的统计曲线。 |
| P3 · p2左 | 区分理想参照与实际器件的非理想因素。 | 无新图。 | 先提出需要检验的偏离，再展示量化资料。 |
| P4 · p2左→右 | 说明模型参数和实测的关系，分别展示两个方向上的响应变化。 | 引 Fig. 3a/b 两组模型曲线。 | 分开记录模型结果和实测输入，避免混淆两者。 |
| P5 · p2右 | 归纳两类统计现象，说明后续处理面对什么问题。 | 无新图，承 Fig. 3。 | 本节止于问题界定，下一节负责说明方法。 |

## DRC

直接以 Results 为题，方法嵌在结果中，先核测法再给材料比较。

### R34　2018 · Qiming Shao　室温电荷自旋转换

[Large Room Temperature Charge-to-Spin Conversion Efficiency in Topological Insulator/CoFeB bilayers](<../assets/library.html#open/Large Room Temperature Charge-to-Spin Conversion Efficiency in Topological Insulator-CoFeB bilayers.pdf>)

**测试与数据**　Results

磁性器件与材料 · 会议论文

引言后直接进入结果，测法与结果同节。通栏无缩进，依短行、句尾和换题读段。末条应用收束保留。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1通栏 | 在同一参照样品上并用 ST-FMR 与二次谐波法，按两套测量和公式分别给出效率。 | 引 Figs. 1、2，图内式 (1)–(4)。 | 先表明两条路径所得值相容，后面材料差异更容易解释。 |
| P2 · p1通栏 | 按材料依次查输运、磁性、热电贡献及角度和磁场依赖。再读电流关系，区分双层总体与校正电流分配后的单层效率。 | 引 Figs. 3–6、Table I。先看条件和干扰，再读材料横比。 | “The average current density…”此前一行恰排满，按同段的量化层记录。明确分母改变，避免把两套效率混排。 |
| P3 · p1通栏 | 将本次效率和已有翻转工作合起来，指向未来应用。 | 无新图，引用前作。 | 用具体已测量结束，应用仍属展望。 |

## SIECPC

按样品、工艺和评价顺序安排，初始模板图与结果图分开。

### R38　2011 · Guan Huang　硅上选择性生长

[Selectively-grown III-V Compound Semiconductor Nano/Micro Structures on Silicon for Optoelectronics Applications](<../assets/library.html#open/Selectively-grown III-V compound semiconductor nano-micro structures on silicon for optoelectronics applications.pdf>)

**工艺与结构**　II. Experimental Details

器件与建模 · 会议论文

把起始形貌、工艺窗口和评价方法分三段，下一节按衬底讨论结果。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p1右→2左 | 给晶向与孔径阵列、掩膜形成和图形转移。展示实际孔阵列，再说明入腔前的表面处理和暴露控制。 | 引 Fig. 1 起始模板 SEM。 | 先建立初始条件，成品形貌的对照才有可追溯起点。 |
| P2 · p2左 | 交代设备、热处理以及真正扫描的生长温区。 | 无图。 | 区分固定准备步骤和自变量。 |
| P3 · p2左 | 交代速率的校准依据，以及形貌和光学各由何种测量判定。 | 无新图，结果图在 §III。 | 用测量终点交给下一节，避免把工艺目标写成已获性能。 |
