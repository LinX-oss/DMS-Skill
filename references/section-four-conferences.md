# 第四部分逐段读图　会议 · 21 篇

[按文章类型选结构](section-four.md) · [重点图文对读](section-four-focus.md) · [期刊篇](section-four-journals.md) · [原件与版本](corpus.md)

P 按正文段落定位，公式和无缩进的紧随解释合读。编号条目、操作模式和补读单独标出。节名按原文，功能分段在各篇开头说明。刊会提示来自本批范文，投稿标准另查 [官方要求](venues.md)。表中“引”指本段原文直接点名，“承”沿用前面已引图，“参”是便于理解的配读建议。页码从本机 PDF 第 1 页起，表示正文所在页，图可排在别页。“图表页”另给对应图表所在 PDF 页，图号相邻且同页时只列一次。最后一栏结合实例给出学习判断。英文节名统一大小写与断词，个别明显拼写按正文还原。

ISCAS R03、R18、R10、R31　/　MWSCAS R17、R35　/　CICC R02、R19　/　IEDM R37、R29　/　INTERMAG R23、R28　/　EDTM R08　/　CSTIC R30　/　ICSICT R25　/　ISOCC R01　/　ICTA R11　/　PEAC R26　/　APCCAS R21　/　DRC R34　/　SIECPC R38

## ISCAS

同一会议有四种阶段。R03 后仿，R18 测量，R10 处理器实现分析，R31 结构实现。先确定证据来自哪里，再选图的横轴和结果动词。

### R03　2022 · Yongqi Hu　低温 DAC

[Cryo-CMOS Model-Enabled 8-Bit Current Steering DAC Design for Quantum Computing](<../assets/library.html#open/Cryo-CMOS Model-Enabled 8-Bit Current Steering DAC Design for Quantum Computing.pdf>)

**版图后仿**　IV. Simulation Results

模拟与混合信号 · 会议论文

第三节处理晶体管尺寸、译码和锁存。第四节先看模型指导的尺寸选择有没有用，再按静态响应、线性和动态性能检查整机。与前人的完整横表放到第五节。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p3右→4左 | 先报版图面积和模型来源。把优化组的电流与未受模型指导的控制电路放在同一温扫中。 | 引 Fig. 6 版图、Fig. 7 两种参考源电流。 〔图表页 p3〕 | 10–298 K 维持 nA 级和对照低于 100 K 供流不足，直接回答尺寸选择的价值。 |
| P2 · p4左 | 读 10 K 码阶和满量程，再解释静态功耗降低及固定负载下上升时间变化。 | 引 Fig. 8 的静态特性、Fig. 9 的温度扫描。 〔图表页 p3、p4〕 | 58.6 至 13.79 μW 是同一设计降温的变化。这一段不再以未优化电路作分母。 |
| P3 · p4左→4右 | 先用 DNL、INL 查第三节设计指标，随后固定采样率检查 SFDR，承认低温略降并提出可能原因。 | 引 Fig. 10、Fig. 11。 〔图表页 p4〕 | 在 110 MS/s 下约 60 到 58 dB。把失分项、可能原因和已证实的指标分开。 |

### R18　2024 · Renhe Chen　异步 SAR ADC

[A 12-bit 75 MS/s Asynchronous SAR ADC with Gain-Boosting Dynamic Comparator](<../assets/library.html#open/A 12-bit 75 MS-s Asynchronous SAR ADC with Gain-Boosting Dynamic Comparator.pdf>)

**芯片实测**　IV. Measurement Results

模拟与混合信号 · 会议论文

第三节结束于寄生、匹配和走线。第四节从芯片实现写到两类性能与功耗分项，再给文献比较。原件以页面图像核段。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p3右 | 先报 28 nm、核心面积，再分别交代数字与模拟电源。 | 无新图。参第三节 Fig. 5 芯片照片。 〔图表页 p3〕 | 同版图不同供电域先说清，便于读后面的整机功耗。 |
| P2 · p3右→4左 | 固定共模和输入幅度，先读低频谱和有效位数，再看奈奎斯特输入时的下降，最后转到码密度法的静态误差。 | 引 Fig. 7a/b、Fig. 8。 〔图表页 p4〕 | SNDR 从 63.8 降至 60.9 dB。孔径抖动以可能原因出现，INL、DNL 结果注明片外校准。 |
| P3 · p4左 | 报总功耗，找最大分量，再分别解释比较器和电容阵列的份额。 | 引 Fig. 9 分解图。 〔图表页 p4〕 | 31% 和 23% 是同一总量中的占比。若要主张某结构省了多少，仍需改动前的对照。 |
| P4 · p4右 | 以表归纳与其他架构的结果，限定为结构简洁时仍可获得相近动态性能和功耗。 | 引 Table II，参下一节收尾。 〔图表页 p4〕 | 采样率不同，结论适合用 comparable。表列 FoM 为 12.7 fJ/转换步，第五节写 11.7，引用需回查。 |

### R10　2026 · Yumeng Yuan　低温 VLSI 流程

[Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing](<../assets/library.html#open/Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing.pdf>)

**系统级评估**　IV. Cryogenic RISC-V Processor Performance

设计自动化 · 会议论文 · Chang He 署名

第三节 P7 统计 17 种标准单元的 EDP。第四节把单元库、前端器件和后端互连一并带进同一处理器。证据来自 EDA 实现及分析，版图不能替代芯片测量。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p4左 | 给出整合的低温设计流程，选择 32 位处理器，展示实现和核心尺寸，将缓冲器数量与驱动能力联系起来。 | 引 Fig. 7。全版图和核心平面图并列，区分含焊盘环的整体与 220 × 270 μm 核心。 〔图表页 p4〕 | 图证明应用对象及位置。缓冲器减少的具体贡献还需实例数量或受控设计对照。 |
| P2 · p4左 | 先用时序分析读出两套配置的最高频率，再固定 0.9 V 和共同的两个时钟点读总功耗。 | 引 Fig. 8。先横向看频率上限，再纵向比较 250、500 MHz 的功率。 〔图表页 p4〕 | 77 K 与 298 K 的峰值约为 666.7 与 500 MHz。正文报同频功耗分别下降 10.8%、7.1%。末尾解释残缺，保留可核的比较。 |
| P3 · p4左 | 分列新旧实现、各自工作点和指标，接着解释漏电、面积与功耗频率比。 | 引 Table I。77 K 有三行，298 K 有两行。综合读表时先匹配频率，再读第三个工作点。 〔图表页 p4〕 | 667 MHz 没有室温对应行。温度、器件与流程一起变，收益归于整套配置。归一化面积列需复核分母，功耗频率比以表中约 28.7 μW/MHz 表达更清楚。 |

### R31　2026 · Tianhao Chen　全并行 Ising 机

[Fully Parallel Ising Machine with MRAM based p-bit Probabilistic Simulated Annealing](<../assets/library.html#open/Fully Parallel Ising Machine with MRAM based p-bit Probabilistic Simulated Annealing.pdf>)

**电路实现**　IV. Circuit Implementation

存储与计算 · 会议论文

第三节最后把算法改动留待第五节验证。中间这节按单元、邻接通信、系统控制三步解释怎样实现。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 A | 从算法需要的输入出发，给基本单元的组成和编码，指出哪一步可省额外的数字乘法器。 | 引 Fig. 4a。 〔图表页 p3〕 | 用运算与部件的对应说明结构节省，具体面积到版图再读。 |
| P2 · p2右→3左 A | 沿采样结果分出邻接数据和状态变化两类输出，交代它们分别送到哪里。 | 承 Fig. 4a。 〔图表页 p3〕 | 把上段局部计算接到下段全局控制。 |
| P3 · p3左→3右 B | 从阵列总图读状态汇集、控制、译码、偏置回送，最后将一轮更新所需周期与反复访存的结构对照。 | 引 Fig. 4b，回引 Fig. 3b。 〔图表页 p3、p2〕 | 一周期一轮是实现特点，完成任务耗时还取决于轮数。第五节分开给算法和电路仿真。 |

## MWSCAS

R17 拉长实验段，直到真实输入脉冲。R35 在结论把方法表与前一节的环振验证合起来。是否另起实验节由需要回答的问题决定。

### R17　2026 · Yiyao Zhu　低温宽带放大器

[A 1.08 mW 0.1 MHz–2.5 GHz Wideband Cryogenic SiGe LNA With 1.54–6 K Noise Temperature for SNSPD Readout](<../assets/library.html#open/A 1.08 mW 0.1 MHz-2.5 GHz Wideband Cryogenic SiGe LNA With 1.54-6 K Noise Temperature for SNSPD Readout.pdf>)

**芯片与应用实测**　IV. Experimental Results and Discussion

传感与读出 · 会议论文 · Xufeng Kou 明列通讯邮箱

第三节末段谈输出匹配和减小振铃。第四节先在射频端检查增益、匹配、噪声与功耗，再接真实探测器，通过脉冲边沿、恢复和基线漂移回答前面的设计问题。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p3左 A | 说明两级放大器的工艺、核心面积、低温台和室温信号调理位置。 | 引 Fig. 4，读芯片、封装和测试系统，区分低温与室温部分。 〔图表页 p3〕 | 0.304 mm² 是核心占地。测试路径决定后面的噪声校正应说明什么。 |
| P2 · p3右→4左 A | 室温测量与仿真起步，固定室温偏置降温观察增益，再在 4 K 重调偏置，依次报匹配、功耗、噪温、压缩点和文献比较。 | 引 Fig. 5、Fig. 6、Fig. 7、Fig. 8a/b、Table I。按偏置条件拆开前后两组，频率扫描与单点最小值分开。 〔图表页 p3、p4〕 | 固定偏置时 2 GHz 增益达 31.5 dB 且带宽变窄。重调后正文提及 5 GHz 的增益，图注和表格按 2.5 GHz 核带内指标。功耗也有更低的前作。 |
| P3 · p4左→4右 B | 把样片接到 SNSPD，解释触发前和恢复后的输入输出基线。 | 引 Fig. 9a/b。实物连接与同一事件的时间轴配读。 〔图表页 p4〕 | 这里 baseline 是零偏电平，目的是判断漂移和恢复。 |
| P4 · p4右 B | 从 t = 0 的事件读峰值比，再检查上升沿、恢复形态、过冲与锁定。 | 承 Fig. 9b。把输入与输出按同一时刻比较。 〔图表页 p4〕 | 0.5 至 7.2 mV 支持约 23.17 dB 的瞬态电压增益。单次脉冲不能直接给出最大计数率。 |

### R35　2026 · Chang He　物理引导解耦网络提参

[Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling](<../assets/library.html#open/Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling.pdf>)

**结论与比较**　IV. Conclusion

神经网络与建模 · 会议论文 · Chang He 署名

第三节 P9 的 101 级环振把模型带回电路。第四节一段五句，以 Table I 归纳方法覆盖，用环振回答能否用于设计，最后限定未来迁移。图表位置靠近第三节，首次正文引表却在第四节。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p4右 | 先命名物理引导的解耦方法。按任务、温度、自动化和电路验证比较两项工作，接着说明温度关系的实现，最后回到流片再提出 FinFET 方向。 | 引 Table I，承 Fig. 8，参 Fig. 4 和 Fig. 7。表中两项对照各缺不同能力，表内没有统一测试集上的时间和误差列。 〔图表页 p4、p3〕 | 另一种 FCN 同样标为高自动化。优势落在多温区、标称与统计并行覆盖、流片验证的组合。BSIM-CMG 是迁移设想。 |

## CICC

两篇正文都把横向表嵌在实测之后，图页与正文分列。补读末段，沿原图号回溯。R02 要与最低温度和相对误差图合读，R19 要与同片开关试验合读。

### R02　2025 · Xingyu Qi　深低温温度传感器

[A PMOS-Based Deep Cryogenic CMOS Temperature Sensor Achieving a Range from 10K to 410K with a Relative Inaccuracy of 0.5% (3σ)](<../assets/library.html#open/A PMOS-Based Deep Cryogenic CMOS Temperature Sensor Achieving a Range from 10K to 410K with a Relative Inaccuracy of 0.5- -3--.pdf>)

**短稿合并**　无独立第四节 · 实测段末的横比与总结

传感与读出 · 会议论文

测温区间和修正后残差已由前文给出。末两段同属第三单元，补读作者怎样从实测转向横比与用途。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p1右 | 先把最低工作温度和相对误差放到同一坐标系，随后以二者同时满足来限定新颖性。 | 引 Fig. 5 右。参 Fig. 4 的校准后残差。 〔图表页 p2〕 | 低到 10 K 与跨 10–410 K 的 0.5% 对应两个轴。首创判断还要核对图外工作。 |
| 补2 · p1右 | 用汇总表按 BJT、电阻和 MOS 三类比较，分别写绝对误差、温区和功耗，再落到片上测温。 | 引 Fig. 6，实际为比较表。 〔图表页 p2〕 | +1.1/−0.9 K 为误差两端，不能写成对称的 ±0.9 K。低功耗用途是由结果引出的判断。 |

### R19　2025 · Yongqi Hu　级联锁相环噪声与杂散抵消

[A Fractional-N Cascaded PLL Employing the Calibration-free Noise-and-Spur Cancellation Technique](<../assets/library.html#open/A Fractional-N Cascaded PLL Employing the Calibration-Free Noise-and-Spur Cancellation Technique.pdf>)

**短稿合并**　无独立第四节 · 实测段末的比较

模拟与混合信号 · 会议论文

上段已用同片开关验证抵消作用并说明共享供电问题。末段列整机指标，把内部控制实验和跨论文比较分开。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p1右 | 用 In conclusion 接横表，报功耗总数、括号内分项和综合指标，再保留无需校准及迁移前景。 | 引 Fig. 6 横表。参 Fig. 5 同片谱线。 〔图表页 p2〕 | 4.48 mW 与 −251.4 dB 说明实现代价和水平。抵消路径的贡献应从前段开关对照读。 |

## IEDM

两篇都把第四节正文放在第 2 页，配图在第 4 页。R29 从阵列实测转到尺寸和背栅估算，R37 从材料转到器件演示。换证据时在首句话说清。

### R37　2021 · Fenghua Xue　窄带半导体异质结

[Narrow-Band Semiconductor Heterostructures for Efficient Spintronic Memory Device Applications](<../assets/library.html#open/Narrow-Band Semiconductor Heterostructures for Efficient Spintronic Memory Device Applications.pdf>)

**器件演示**　IV. SOT Switching in CoFeB/Ti/InSb/CdTe

磁性器件与材料 · 会议论文

第三节围绕扭矩效率和界面来源。这里换成实际翻转能否发生，最后才引出阈值与既有重金属的比较。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 | 用器件设想引入微米尺寸样品。按插层、磁滞回线、辅助场下的电流翻转、并联导电模型和横向比较推进。 | 依次引 Figs. 16–20。示意、装置、磁性检查、开关数据、比较各用一图。 〔图表页 p4〕 | 翻转实验注明 300 K、面内 300 mT。约 4×10⁹ A/m² 是换算，横图标 298 K。百倍是作者对文献的概括，应分别核每根柱。 |

### R29　2024 · Puyang Huang　无场翻转 MRAM

[Field-Free Rashba-Type Crystal Torque MRAM with High Efficiency and Thermal Stability](<../assets/library.html#open/Field-Free Rashba-Type Crystal Torque MRAM with High Efficiency and Thermal Stability.pdf>)

**性能外推**　IV. Performance Estimation of Nano-Scale and Voltage-Controlled CT-MRAM

磁性器件与材料 · 会议论文

第三节末尾已给阵列温扫的阈值。第四节改问尺寸缩小与背栅调控会怎样，节名提前把证据切到估算。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 | 先交代缩放所依据的对称性假设，再用宏自旋读翻转时间，以另一种尺度的模拟核查 50 nm 情形。 | 引 Fig. 16a/b。 〔图表页 p4〕 | 4.5 ns 内的轨迹与小尺寸翻转回答不同问题，均为模拟。不能写成 50 nm 流片速度。 |
| P2 · p2右 | 从绝缘层可作背栅起笔，并列 0 与 −1.8 V 的界面系数，再将变化换算成阈值电流密度。 | 引 Fig. 17，TCAD 分布与标值。 〔图表页 p4〕 | 保留文中估算下降 11.2% 的口径。图示 7.5 和 6.6 的圆整数换算约 12%，复用需核原值。 |

## INTERMAG

R23 用末段控制实验辨别机理，R28 在独立结论中总结厚度规律。短篇可让对照图承担最后一次论证。

### R23　2023 · Xianzhe Chen　反铁磁矩控制

[Control of spin currents and antiferromagnetic moments via topological surface states for ultralow energy consumption](<../assets/library.html#open/Control of spin currents and antiferromagnetic moments via topological surface states for ultralow energy consumption.pdf>)

**短稿合并**　无独立第四节 · II 末段的机理辨别

磁性器件与材料 · 会议短稿

引言后的两节完成观测和机制检验，随后进入致谢与参考文献。补读末段如何从“观察到变化”走到“区分解释”。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p2左→2右 | 先给热弹应变与自旋力矩对电流方向的不同预期，再改变脉冲极性，并用磁场把可转动状态换成钉扎状态。最后联系已有体系。 | 引 Fig. 2a、c，再回 b。 〔图表页 p2〕 | 1 T 见到随极性变化的响应，5 T 近乎不变。两个条件合用才能说明竞争解释为何受限。 |

### R28　2024 · Puyang Huang　势垒厚度与 VCMA

[Enhancement of Voltage-Controlled Magnetic Anisotropy in Orthogonally-Magnetized CoFeB/MgO/CoFeB](<../assets/library.html#open/Enhancement of Voltage-Controlled Magnetic Anisotropy in Orthogonally-Magnetized CoFeB-MgO-CoFeB.pdf>)

**结论回收**　IV. Conclusion

磁性器件与材料 · 会议短稿

第三节先量出中间厚度的峰值，再从频率、面积与界面电容追查原因。结尾把这两个结果缩成可调的工艺量。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 | 先限定材料体系和厚度变化，再用界面项解释增强，最后指出对器件优化的启发。 | 无新图。参 Fig. 2b 厚度比较与 Fig. 3 的电容证据。 〔图表页 p2〕 | 能支持厚度可调及所测点中间值较高。跨材料或任意厚度的最优值需另证。 |

## EDTM

R08 依粗体题头分节。数字和模拟应用各用一个段落，按约束、改动、后仿结果写，图集中于下页。

### R08　2021 · Zewei Wang　低温 EDA 平台

[Designing EDA-Compatible Cryogenic CMOS Platform for Quantum Computing Applications](<../assets/library.html#open/Designing EDA-Compatible Cryogenic CMOS Platform for Quantum Computing Applications.pdf>)

**平台应用**　无编号 · EDA-Compatible Platform for Cryo-IC Design

设计自动化 · 会议论文

前一单元说明后端互连和无源器件的温度特性。这里用已有校准数据搭建模型与库，问两个互补模块能否在平台上完成设计。依据独立黑体题头划为第四单元。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2左 | 从库的依据写到量子读出场景，解释存储器位置和信号为什么先需要放大。 | 引 Fig. 5a，参同图版图。 〔图表页 p3〕 | 交代两个应用例选择的理由，架构图只能说明接口需要。 |
| P2 · p2左→2右 | 用 SRAM 示范数字侧。按单元尺寸、外围设计、读写时间和漏电四步推进。 | 引 Fig. 6。读写两系列与漏电分面读。 〔图表页 p3〕 | 仿真中读、写时间分别减少约 10%、21%。漏电数量级另报，参照是同一电路的较高温度。 |
| P3 · p2右 | 用 LNA 示范模拟侧。从输入约束反推反馈拓扑和一级增益，再读噪声、增益与规格表。 | 引 Fig. 7、Fig. 8、Table 1。 〔图表页 p3〕 | 后仿对比温度、规格对照设计目标。两个电路例支撑平台能用于设计，尚未构成系统实测。 |

## CSTIC

R30 的结尾将多项工艺变化压成选择范围。复用前逐一核对变量方向、坐标和判据。

### R30　2023 · Tongtong Luan　FinFET 寄生电阻优化

[FinFET Source/Drain Parasitic Resistance Optimization by TCAD Simulation](<../assets/library.html#open/FinFet Source-Drain Parasitic Resistance Optimization by TCAD Simulation.pdf>)

**结论与范围**　Conclusion

器件与建模 · 会议论文 · Xufeng Kou 明列通讯邮箱

第三单元已按同漏电和交直流权衡分别扫四个变量。结论将“主导寄生来自哪里”和“综合性能选什么范围”写在一起，保留原未编号标题。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p3右 | 先回顾分阻提取，指出主导项和四个变量，再用交直流判据收拢工艺窗口，末句逐一列值。 | 无新图。参 Figure 2 的分量，承 Figures 3–6 的两类指标。 〔图表页 p2、p3〕 | 第三部分 Fin width 段称变窄会增大 Rspa，结论把减小鳍宽列入降低 Rspa 的方向。Fig. 6a 的 ΔRspa 随鳍宽增加而下降，支持前一节正文。结论中的反向措辞不直接沿用。 |

## ICSICT

R25 在模型对比前交代数据与误差定义，再用两组参数扫描和一个局部实例回答哪些工况受益。

### R25　2018 · Rusong Weng　供电噪声估计

[Deep Learning for Spatial Supply Noise Estimation in a Processor Chip](<../assets/library.html#open/Deep Learning for Spatial Supply Noise Estimation in a Processor Chip.pdf>)

**模型评测**　IV. Experimental Results

神经网络与建模 · 会议论文

第三节以训练损失结束。第四节先规定用哪些输入、哪些测试样本和什么相对误差比较，再用两组参数扫描找出线性模型占优和非线性模型占优的区域。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 A | 列 9 个传感器、17 个热点、训练和测试分配，再写优化器、多次训练择优。 | 无新图。参第三节式 (4)。 | 10,000 与 114,000 分开。原文没明确择优用哪个集合，迁移时交代验证集和重复分布。 |
| P2 · p2右 B | 指明比较文献 [8] 的线性模型和 19 个任务，并声明两法共用传感器、热点和训练测试划分。 | 无新图。 | 公平性条件在报数字之前出现。相同样本只有配合相同选模规则才足够。 |
| P3 · p2右 B | 给相对误差的范数形式，再说每个任务报告平均值。 | 式 (5)，无新图。 | 训练目标与评估量分开。该式用整体平方和，不能换成逐点相对误差再平均。 |
| P4 · p2右→3左 B | 回顾负载模型的两个参数，解释实际芯片为什么需要扫描它们。 | 回引式 (1)，参 Fig. 3。 〔图表页 p2〕 | 用物理条件选择压力测试，给后面的交叉点实际含义。 |
| P5 · p3左→3右 B | 交代明细表与平均曲线的分工。先定 β 扫 α，再固定 α 扫 β，末尾放大一个热点的一段波形。 | 引 Tables I–II、Figs. 4–6。图表顺序与排版顺序不同。 〔图表页 p3、p4〕 | Table I 的 α=1.2 时线性误差较小，α=2 时网络较小。两张表的共同角点数字有差别，需分表报。单热点仅说明局部形态。 |
| P6 · p4左 B | 总结近线性与小负载时旧法表现，再说明非线性或负载加重时的变化。 | 无新图。承 Figs. 4–6。 〔图表页 p3〕 | 学它先划对照仍适用的区域。曲线有交叉，正文应用判断应收在已验证区间。 |

## ISOCC

R01 把实验对照留在第三节，用一段把单元特点与面积、单次读写能量配对。

### R01　2024 · Jiapei Zheng　3T1C eDRAM

[A 28-nm 10.4-fJ/b Cryogenic embedded DRAM with 3T1C Gain Cell and MBIST at 4-Kelvin](<../assets/library.html#open/A 28-nm 10.4-fJ-b Cryogenic embedded DRAM with 3T1C Gain Cell and MBIST at 4-Kelvin.pdf>)

**结论回收**　IV. Conclusion

存储与计算 · 会议论文

第三节把测试环境、功耗、保持时间、对比表和芯片照片压在一段。收尾从这些结果中选出最能描述存储单元的面积和读写开销。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p2右 | 首句说使用场景与 3T1C，第二句列版图、刷新和自测，再用三个数定型。 | 无新图。参第三节 Fig. 3 的温扫、Table I 的实现对照、Fig. 4 的版图实物。 〔图表页 p2〕 | 读能量正文 4.95、结论 4.9 fJ/b。复写保留出处和精度。静态功耗随温度降低的比例也不能直接套给读写能量。 |

## ICTA

R11 收尾强调免额外调整，论据是前节温扫中固定的设定。部件与整环的温区应分开。

### R11　2023 · Haoyuan Gao　低温数字锁相环

[INVITED PAPER: A 4.5-5.4GHz Digital Bang-Bang PLL for Cryogenic Applications](<../assets/library.html#open/INVITED PAPER A 4.5-5.4GHz Digital Bang-Bang PLL for Cryogenic Applications.pdf>)

**结论回收**　IV. Conclusion

模拟与混合信号 · 会议受邀稿

第三节末尾特意说明扫温时没有调整供电和环路设定。这一条件成了结论中设计方法最有说服力的卖点。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p4左 | 以应用温度开头，再给模型指导和无需额外修调的关系，单列 DCO 的低频噪声，末句归回实测。 | 无新图。参第三节 Fig. 9、Table I 的振荡器和 Fig. 11、Table II 的整环。 〔图表页 p3、p4〕 | 固定设定是比较前提。4.2 K 的部件数据不外推为整环工作点。综合指标的比较还应保留各自参考频率。 |

## PEAC

R26 的效率峰值、最大输出和损耗归因对应三个不同负载问题。每项随数字写明电流。

### R26　2026 · Zeyu Wu　低温平面电感

[Design and Evaluation of Air-Coupled Planar Inductors for Cryogenic Voltage Regulators](<../assets/library.html#open/Design and Evaluation of Air-Coupled Planar Inductors for Cryogenic Voltage Regulators.pdf>)

**结论回收**　IV. Conclusion

电能变换 · 会议论文

第三节末段在 60 A 拆估算损耗，给出绕组主导解释。结论倒回几何优化和电感约束，再按元件、样机、效率和应用依次放大尺度。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p6左→6右 | 先写双温约束、电感近似不变与电阻下降，再给样机尺寸和频率。把两个拟合峰值与对应电流成对报出，另列演示电流上限和功率密度。 | 无新图。参 Fig. 9 效率实测及拟合、Fig. 10 同电流损耗估算。 〔图表页 p6〕 | 峰值效率提升 11.28 个百分点，两个峰值分别在约 40、72 A。300 A 为最大展示电流，另列在峰值负载之后。 |

## APCCAS

R21 的实物与统计表都在前一节。结尾只收束样本能说明的现象，另提潜在用途。

### R21　2024 · Zirui Wang　随机数发生器后处理

[A Lightweight Post-Processing Method for Voltage-Controlled MTJ based True Random Number Generator](<../assets/library.html#open/A Lightweight Post-Processing Method for Voltage-Controlled MTJ based True Random Number Generator.pdf>)

**结论回收**　IV. Conclusion

存储与计算 · 会议论文

第三节末段已经给了样片数据表。这里只看论文如何从已展示的现象、硬件实现和统计观察收至应用边界。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p4右 | 第一句把观察和实现并写，第二句回扣已有测试，最后一句用潜在用途把其他器件留给后续。 | 无新图。参第三节 Fig. 7、Tables I–II 的平台、开销与统计结果。 〔图表页 p4〕 | 正文只列所测样本和表内项目的结果。其他器件只作可能用途，独立验证范围另述。 |

## DRC

R34 直接在 Results 末尾换归一化对象并引出应用。按原刊单栏的自然段补读。

### R34　2018 · Qiming Shao　室温电荷自旋转换

[Large Room Temperature Charge-to-Spin Conversion Efficiency in Topological Insulator/CoFeB bilayers](<../assets/library.html#open/Large Room Temperature Charge-to-Spin Conversion Efficiency in Topological Insulator-CoFeB bilayers.pdf>)

**短稿合并**　无独立第四节 · Results 末段与应用句

磁性器件与材料 · 会议论文

单栏 Results 在材料比较后直接以应用句结束。补读怎样改变归一化分母，以及最后一句怎样从本次结果走向潜在用途。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| 补1 · p1通栏 | 接上两种测法，排查热电贡献，以角度和外场的两条路径交叉提取，再从双层转换效率转到各材料层的效率。 | 引 Figs. 3–6、Table I。 〔图表页 p2〕 | 同一样品按整体与单层电流归一化得到 0.75 与 8.33 这两组中心值，不能把它们相除当作器件提升。 |
| 补2 · p1通栏 | 将本次效率与文献已展示的翻转共同指向存储应用。 | 无新图。承 Table I，另引 [7–8]。 〔图表页 p2〕 | 区分自己测了什么、引用支持了什么、应用还缺什么。 |

## SIECPC

R38 把形貌与发光分成两件可观察的事实，再写集成前提。工艺证据与应用前景的动词不同。

### R38　2011 · Guan Huang　硅上选择性生长

[Selectively-grown III-V Compound Semiconductor Nano/Micro Structures on Silicon for Optoelectronics Applications](<../assets/library.html#open/Selectively-grown III-V compound semiconductor nano-micro structures on silicon for optoelectronics applications.pdf>)

**结论回收**　IV. Conclusion

器件与建模 · 会议论文

第三节在 80 K 给发光谱，并以层厚不均解释线宽的可能来源。结尾将生长形貌与光学现象合并成工艺判断。

| 段与位置 | 这段怎么写 | 图表怎样配合 | 强调的差别与衔接 |
|---|---|---|---|
| P1 · p3右 | 先写选择生长，再以晶面推测缺陷变化，补发光观察，最后明确实现发光器件所需的后续工艺。 | 无新图。参 Figs. 3–4 的形貌和 Fig. 5 的发光谱。 〔图表页 p3〕 | 形貌、光学信号各有证据。缺陷减少属于解释，系统集成属于前景。 |
