# 从原图读到结论　15 篇精读与英文学写

[离线原图与原段对读](<../assets/library.html#open/第五部分与结论对读.html>) · [通用写法](section-five.md) · [首尾对照](section-five-endings.md) · [Chang He 六篇逐句](sentence-five-he.md) · [另九篇逐句](sentence-five-kou.md)

按“题意、上段、主图、能写什么、如何措辞”的顺序使用。各题的越界句是为练习特意拟出的反例，并非作者原话。英语示范按原文证据重新写成，允许将前文的必要条件带回结尾。不要将文献的数值和结论移入自己的工作。PDF 节选只供本机对读，引用时回正式出版物。

前六篇有 Chang He 署名，R12、R35 为一作。后九篇与其中四篇共同构成 Xufeng Kou 明列通讯或通讯邮箱的十三篇样本。以下按论文描述行文，不将某句话归于个人。

## R12　EDL · 2026　为什么结论保留开关比，省略了环振功耗降幅？

[低阈值工艺](<../assets/library.html#open/Sub-0.2 V-VTH Cryo-CMOS Technology via Halo Implantation and Metal-Gate Engineering.pdf>)

**接上段**　第四节末句把 77 K、610 MHz 的功耗优势归到阈值调节允许降低供电。第五节改由工艺作主语，再将读者带回“低压还能开得动、关得住吗”。

- p3　Fig. 6 · 环振仿真。先锁 77 K 和 610 MHz，再看 uLVT 的 0.9 V 与 Cryo 的 0.6 V。4.59 与 2.94 mW 都是模拟总功耗。
- p2　Fig. 3 · 器件实测。沿 d 看 77 K 下开关比与所需过驱动。0.6 V 供电由第三节末句补足，10⁷ 是最高开关比。
- p3　Fig. 5 · 同温工艺比较。b 在等过驱动下比较，c 扫过驱动电压，d 在 0.6 与 0.9 V 供电下读饱和电流。由此解释低阈值怎样留出降压空间。

**可支持**　工艺支持 77 K 低压运行，环振同频对照给出电路层面的仿真后果。

**越界例**　在 0.6 V 同供电下，环振实测功耗比 uLVT 低 37%。

**判断**　同频、同温，电压不同。按图值 (4.59−2.94)/4.59 约为 35.95%，正文为 37%。保留差异。结论原段用 allow for 落实运行条件，用 may 引出系统意义。这个选择保住了与标题最直接相关的器件判断。

**自拟英文**　At 77 K, the 28-nm devices reached an on/off ratio of up to 10⁷ at 0.6 V. In simulations of a 215-stage ring oscillator at 610 MHz, the cryogenic design required 0.6 V, compared with 0.9 V for the uLVT design.

**迁移**　工艺稿先写可调量让哪个工作窗口成为可能，再给一个下游结果。若主结果是实测而应用结果仅有仿真，换句并换主语。

## R35　MWSCAS · 2026　同类网络也能自动化，怎样写出自己的差别？

[物理引导解耦网络提参](<../assets/library.html#open/Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling.pdf>)

**接上段**　前一段刚展示所提模型与已流片的 101 级环振。论文在 IV 直接进入结论。首句重新命名方法，第二句才用表格说明它补上了原路线缺少的哪几项能力。

- p4　Table I · 对照方法。先遮住 This work。两项前作都只列一个温度，TED 的 FCN 也已实现高自动化。再对照任务、温度和流片验证三行。
- p4　Fig. 8 · 环振与角点。先区分实测点、TT 线与 FF/SS 包络。位置吻合支持链路可用，单张包络图不能给提参时间或统计覆盖概率。

**可支持**　在表内三种方法中，这项工作同时覆盖多温、标称与统计，并报告流片电路核对。

**越界例**　表内已证实解耦网络在相同计算预算下比既有 FCN 更快、更准。

**判断**　S2 用表比较能完成哪些事，S3 说替换了哪类表达，S4 用环振回答是否可用。Table I 没有同任务墙钟时间或统一留出误差，Fig. 8 的横轴是温度。正文的效率措辞不能移为已量化的提速。

**自拟英文**　The extraction flow covers both nominal and statistical calibration from 4.2 to 298 K. For a fabricated 101-stage ring oscillator, the measured frequencies fell within the simulated process-corner bounds at the sampled temperatures.

**迁移**　自动化论文先区分任务覆盖、耗时、误差、下游可用性。若要写更快，在同一任务、相同停止条件和算力下分阶段计时，明确哪些人工步骤计入。

## R05　TCAS-II · 2026　怎样让两个模块共用一句而不混掉口径？

[低温基准源与稳压器](<../assets/library.html#open/Cryogenic Model-Guided All-CMOS Voltage Reference and LDO for 30-298 K Operation With a 34.5 ppm-K Temperature Coefficient.pdf>)

**接上段**　III 分别写了参考源和稳压器。IV 先把两者装回一套低温 PDK 设计，再用并列结构按相同顺序压缩规格。

- p5　Table I · 性能与脚注。沿 This Work 列核修调、温区、单位和上标。负载调整率行的 b 接仿真脚注。
- p4　Fig. 5 · 双模块温扫。按上、下两幅对齐 VR、LDO，先分未修调和修调，再读随温斜率。
- p5　Fig. 8 · 实测和后仿。a、b、c 的证据性质不同。c 的负载瞬态是模拟，不能把整图称作芯片实测。

**可支持**　两路温度系数可按模块成对报告，LDO 负载调整率另注后仿。

**越界例**　结论把温度系数和负载调整率放在同段，因此二者都可写成实测。

**判断**　S2 中两个温度系数和两路电压按同一顺序排列，respectively 才有唯一指向。S3 把面积和负载能力压进一句时，读者很容易漏看表注。新稿让测量和仿真各有谓语。

**自拟英文**　After trimming, the voltage reference and LDO exhibited temperature coefficients of 55.58 and 34.51 ppm/K, respectively. Post-layout simulation yielded a load regulation of 0.4 mV/mA for the LDO.

**迁移**　双模块稿统一图例、列头和句中排序。若两项规格使用不同证据，另起短句比继续并列清楚。

## R09　JEDS · 2025　平台论文如何把“覆盖范围”写成设计价值？

[统计模型与 PDK](<../assets/library.html#open/Generic Cryogenic CMOS Device Modeling and EDA-Compatible Platform for Reliable Cryogenic IC Design.pdf>)

**接上段**　III 末从原电路在低温下停滞写到修正通路恢复响应。IV 把这次设计判断放回器件实测、变异分析和电路仿真的完整流程。

- p9　Fig. 19 · 原路径与修正。先看 a 标出的失效节点，再看 b 的前放改动与 c 的两条输出。找出 10 K 下新路径解决的具体问题。
- p9　Fig. 18 · 阵列核验。a、b 给读写和电流，c 才是测量点与模型的核对。两个应用例证据不同。

**可支持**　平台既有模型对实测的核验，也展示了模型怎样帮助低温电路改型。

**越界例**　两个电路都已在同一统计样本上实测，足以声明全平台平均误差最小。

**判断**　首句由三项任务界定平台，第二句用数据和统计分析说明模型依据，末句用 By extending 连接设计应用。把“可以设计”和“电路已制成并实测”放在不同句子。

**自拟英文**　The cryogenic PDK linked device characterization to circuit simulation at 10 K. In the flash-ADC example, transient simulations distinguished the stalled conventional input stage from the response obtained after modifying the preamplifier.

**迁移**　通用平台稿至少给一个“据此改变了哪个设计决定”的例子。若要比较覆盖率，先写任务全集、完成判据和未覆盖项。

## R10　ISCAS · 2026　一个 or 怎样保护两组不同工作点？

[低温 VLSI 流程](<../assets/library.html#open/Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing.pdf>)

**接上段**　第四节末表把同温设计的多个频率和另一套室温设计并列。第五节将两个收益都写在处理器层面。摘要提过的门级能延积留在原层级。

- p4　Table I · 工作点。只配两套配置都有的频率。250 MHz 为 8.04→7.17 mW，500 MHz 为 15.47→14.38 mW。667 MHz 没有室温配对行。
- p4　Fig. 8 · 频率上限。按相同供电读两个频率上限，再沿 250 MHz 的竖线读功耗。两条箭头回答不同问题。

**可支持**　同电压下最高频率提高约 33%。在 250 MHz 下，仿真功耗下降约 10.8%。

**越界例**　新实现可在最高频率运行时同时把功耗下降 10.8%。

**判断**　S2 的 or 将可选工作点隔开。250 MHz 降约 10.82%，500 MHz 降约 7.05%。原页长句中 with 和 unveil 接续不顺，BEOL 也有印刷问题。学条件安排，仿写改作两个完整句。

**自拟英文**　At the same supply voltage, the simulated maximum clock frequency increased from 500 MHz for the 298 K design to about 667 MHz for the 77 K design. At 250 MHz, the respective power estimates were 8.04 and 7.17 mW.

**迁移**　速度、精度、数据量、能耗常对应不同工作点。先用两句分别锁定约束，只有同一次运行同时实现的结果才可合到 while 后。

## R24　JQE · 2026　什么时候值得把讨论与结论分成两节？

[跨温区光电二极管](<../assets/library.html#open/Cryogenic to Room-Temperature Characterization of Modified Uni-Traveling-Carrier Photodiodes.pdf>)

**接上段**　IV 已经给出带宽曲线。V 解释 −5 V 和零偏压为何不同，VI 再把已验证的限制与候选改法分段。用相同器件的另一种偏压检验解释力。

- p6　Fig. 11 · 两种偏压。红线随降温总体下降，约 50 K 有浅峰。蓝线接近 4.5 GHz。纵轴是估算的渡越限制带宽。
- p5　Fig. 10 · RC 限制与总响应。同一偏压处看不同温度的 RC 曲线是否足以解释总带宽变化。再回式 (3) 看两个限制如何合成。
- p6　Fig. 12 · 吸收区电场。辨认吸收层不同位置与温度的场峰。模拟支持传输解释，没有新版结构的实验曲线。
- p5　Fig. 8 · 实测总带宽。这是总带宽的实验入口。零偏约 4 GHz，与 Fig. 11 的 4.5 GHz 含义不同。

**可支持**　数据和等效电路支持渡越限制这一解释，改变吸收层是下一版可验证的建议。

**越界例**　模拟电场已经证明重新设计的吸收层在全温区提高了实测带宽。

**判断**　V 先用两种限制量竞争，再以偏压对照检验机制。VI 第一段用 demonstrated 和 shows 分开实测与分析，第二段用 could 提出结构改进。没有新结构对照，就让建议停在可能性。

**自拟英文**　At zero bias, the measured bandwidth remained near 4 GHz from 300 to 5 K. The equivalent-circuit analysis points to an electron transit-time limit under reverse bias. Extending the intrinsic region could help preserve the absorber field upon cooling.

**迁移**　讨论段先排查一个有竞争力的解释，再让留下的解释覆盖两个条件。未来设计要写成下一次可以改变、可以测量的变量。

## R04　JEDS · 2022　怎样从多幅拟合图写到模型适用范围？

[射频器件建模](<../assets/library.html#open/Cryogenic CMOS RF Device Modeling for Scalable Quantum Computer Design.pdf>)

**接上段**　III 由寄生项的提取走到模型验证。IV 结论把全套 S 参数留在正文，随后单独给参数转换，方便复核。

- p6　Fig. 10 · S 参数幅值。先在对应器件下分辨测量点和模型线，再看每个幅度量走完整个频率轴。
- p7　Fig. 11 · 复平面验证。同温同行，NMOS 与 PMOS 分列。沿 298、150、6 K 对照复平面轨迹，注意此图选用的尺寸和偏置。

**可支持**　幅度与复平面都经过对照，可以说明所列尺寸、温度及偏置下的描述能力。

**越界例**　曲线视觉重合已经证明新模型相对所有已有射频模型的误差最小。

**判断**　S1 给数据来源，S2 点到建模中加入的几何效应，S3 让读者知道这项能力服务的设计任务。比较对象是器件响应，追加同一留出集上的旧模型结果之后才能比较两种方法的误差。

**自拟英文**　The extracted RF model reproduced the measured S-parameter trends over the tested device geometries. For the selected NMOS and PMOS devices, the simulated and measured trajectories also agreed on the Smith charts at 298, 150, and 6 K.

**迁移**　动态模型除了幅值，通常还要问相位、时序或状态轨迹能否复现。能改变判断的第二个观测量放在主文，通用转换留给附录。

## R13　EDL · 2020　结论能否再放最关键的一组对照？

[低温栅几何效应](<../assets/library.html#open/Temperature-Driven Gate Geometry Effects in Nanoscale Cryogenic MOSFETs.pdf>)

**接上段**　前节已经解释温度与几何依赖。IV 第一段实际承担最后的模型验证，第二段才讨论迁移。它给短篇保留了一幅能区分新旧方法的图。

- p3　Fig. 4 · 原模型与修正模型。按 a–d 的极性和几何锁定面板。颜色编码温度，虚线、实线和点分别对应旧模型、新模型和测量。看低温下原模型从哪里开始偏离实测点。
- p2　Fig. 2 · 物理量回查。回查 n 因子和迁移率，区分参数是否合理与曲线是否像。此处是物理一致性核验。

**可支持**　在已测的两种极性和图示几何下，同一套参数改善了低温转移趋势的描述。

**越界例**　使用一套参数意味着对任意新工艺和未测尺寸都无需重新标定。

**判断**　第一段 By using only … 把参数预算放在最显眼的位置。Fig. 4 给直接对照，随后回前图检查物理量。第二段换成 can、might，表达跨工艺和 PDK 的可能性。原文高温端写 298 K，图内标 300 K，示范避免混用。

**自拟英文**　With one parameter set, the modified model captured the measured low-temperature transfer trends of both transistor polarities for the two geometries shown. The original model deviated at low temperatures even where it reproduced the room-temperature data.

**迁移**　若目标期刊将新结果集中在 Results，就把这一段放在 Results 末端。保持“共同参数预算、对照失效区、修正后变化、物理量回验”的次序。

## R14　EDL · 2026　怎样写多项优势又保留测试条件？

[底钉扎 VCMA-MRAM](<../assets/library.html#open/12-in Bottom-Pinned VCMA-MRAM Devices With 0.6 ns Switching Speed- 30 fJ-bit Write Energy- and 1014 Endurance.pdf>)

**接上段**　III 分开给结构、速度、耐久和写错率。IV 第一句对最近的顶钉扎前作，第二句换成其他存储路线，末句再收回应用价值。

- p3　Fig. 4 · 不同脉冲下的测试。读 b 的 2.4 V、25 mT，再读 c 的 2.1 V、3 ns。两幅来自不同试验。
- p3　Table I · 横向比较。耐久列多用大于号，写能量有估算脚注。检查结构尺寸、单位及各列文献。

**可支持**　速度与耐久分别报脉冲条件，30 fJ/bit 标估计，横向寿命只比较已展示水平。

**越界例**　同一 0.6 ns 脉冲已经验证 10¹⁴ 次耐久，且两处寿命下限可直接相除得寿命倍数。

**判断**　S1 与 S2 有不同对手。新闻式并列数字会掩盖各自的测试条件。把最强结果分两句，句子稍长，验证条件却能一眼读清。两个试验下限不足以确定真实失效寿命比。

**自拟英文**　Switching was observed at 0.6 ns with a 2.4-V pulse and a 25-mT in-plane field. In a separate endurance test using 2.1-V, 3-ns pulses, the resistance states remained stable through 10¹⁴ cycles.

**迁移**　同一器件的峰值、耐久、最低误差和能量若来自不同设定，分别挂条件。图注用测试设置区分面板，表注给推算公式。

## R15　JSSC · 2026　怎样把消融、文献位置和最终指标写成三种句子？

[免校准级联锁相环](<../assets/library.html#open/A -251.4-dB FoM Calibration-Free Fractional-N Cascaded PLL With Wideband Oversampling Noise-and-Spur Cancellation.pdf>)

**接上段**　IV 末端预测一级受抑后会露出二级噪声底。V 先给测量边界，再用同片开关检验作用，最后看横表和散点。VI 只保留有可比口径的指标。

- p12　Fig. 24 · 同一芯片开关。按标注读关 619 fs、开且含杂散 127.8 fs、开且去杂散 114.7 fs。前两者可作主比较。
- p13　Table II · 统一口径。找两行 jitter 和三种 FoM。−251.4 dB 对应 FoM_S，不能把去杂散值代回含杂散的一行。
- p14　Fig. 30 · 文献位置。a 先看抖动与最差杂散，b 再看参考频率与 FoM。星号回答多目标位置，样本限图示年份与会议。

**可支持**　在相同积分口径下，开启路径后整机抖动下降约 79.4%。文献比较再限定参考频率与校准条件。

**越界例**　开启路径得到 114.7 fs，可与包含杂散的关闭态直接计算整机降幅并宣布单项纪录。

**判断**　V 的第 4 段先写变化，再解释带外为何几乎不变。第 6 段用 among 限定比较集合。VI 末句报 127.8 fs，并把 4.48 mW 和 0.24 mm² 放在同一芯片名下。结论中泛称 FoM，查表可恢复下标。

**自拟英文**　With fractional spurs included, enabling the cancellation path reduced the measured rms jitter from 619 to 127.8 fs over the 10-kHz to 100-MHz integration range. The PLL consumed 4.48 mW with a 100-MHz reference.

**迁移**　建模稿先用单项开关确认增益，再给外部基线的位置。去异常值、缩频带、换测试子集后得到的更好数值单独报告。

## R17　MWSCAS · 2026　为什么最后一项实测要回到真实输入？

[低温宽带放大器](<../assets/library.html#open/A 1.08 mW 0.1 MHz-2.5 GHz Wideband Cryogenic SiGe LNA With 1.54-6 K Noise Temperature for SNSPD Readout.pdf>)

**接上段**　上一段已从脉冲峰值追到恢复。V 重新选定共同频段，按电路特征、核心规格、代价和真实输入的次序收尾。

- p4　Fig. 9 · 时域验证。b 的输入 0.5 mV、输出 7.2 mV。相同事件取幅值比，用 20 log₁₀(7.2/0.5) 约得 23.17 dB。
- p4　Fig. 7 · 频段与匹配。频率轴延到 5 GHz。按图注和 V 读增益及端口匹配共同声明的频段，不能只看横轴终点。
- p4　Fig. 8 · 噪温与压缩。a 的 1.54 K 是最低噪温，b 的 −5.3 dBm 是输出参考压缩点。两个量不共用同一个横轴。

**可支持**　给目标频段的增益和匹配，再以实测脉冲的幅值与形状验证读出任务。

**越界例**　一次脉冲的 23.17 dB 已经给出全带保证增益和阵列最大计数率。

**判断**　结尾六句把每组数字分给自己的主语。S3 用 while 同列噪温和代价，S5 换成 Time-domain tests，让读者从频域规格回到真实任务。阵列规模仍待系统验证。

**自拟英文**　At 4 K, the LNA provided 19–23 dB of gain over the specified 0.1-MHz to 2.5-GHz band while consuming 1.08 mW. In a time-domain test, a 0.5-mV detector pulse produced a 7.2-mV output pulse.

**迁移**　动态系统优先给同一输入事件下的参考和预测轨迹。幅值比、延迟、恢复、稳定性逐项归属，单次事件不外推为最坏情况。

## R22　TCAS-II · 2024　误码率降到约四十分之一，能说良率提高四十倍吗？

[MRAM 动态偏置](<../assets/library.html#open/A Read Margin Enhancement Circuit With Dynamic Bias Optimization for MRAM.pdf>)

**接上段**　IV 先看跟踪和感测裕量，再给两类感放的误码率及代价。V 用三句并入小结。最值得检查的是 S2 将两个不同分母的量压在一起。

- p5　Table II · 误码与代价。固定 OCSA，25–125 °C 范围内最大 BER 从 3.45×10⁻³ 到 8.71×10⁻⁵，读能量从 0.82 到 0.87 pJ/bit，读时间同为 6 ns。
- p4　Fig. 9 · 跟踪精度。横轴分别为器件参数、温度。先确认相对于理想偏置的跟踪，再看工艺角，勿与读出成功率混写。
- p5　Fig. 11 · 两温误码。两幅对应 25 和 125 °C，每种感放先比较是否开启。表的最大值与某一条曲线的单点有不同定义。

**可支持**　在给定变异和温度范围内，开启 DBO 后 OCSA 的最大模拟 BER 降到约 1/39.6，读能量增加。

**越界例**　同一张表足以证明阵列良率提高了约 39.6 倍，而且没有能耗代价。

**判断**　同感放下相除得到 LSA 约 73.1、OCSA 约 39.6，都是最大 BER 比。读出良率还需定义样本、事件和阵列判据。表注说明开启时裕量提取另用 1.1 V。S3 的可改进搜索方向不算已有结果。

**自拟英文**　At 5% variation, enabling DBO reduced the maximum simulated OCSA bit error rate over 25–125 °C from 3.45 × 10⁻³ to 8.71 × 10⁻⁵. Read energy increased from 0.82 to 0.87 pJ/bit at the same 6-ns read time.

**迁移**　用误差定义写结论。把误差下降换算成达标率、良率或系统可靠性时，必须有门槛、分母和相应观测。

## R30　CSTIC · 2023　结尾能否把一个折中窗口写成单调规律？

[FinFET 寄生电阻优化](<../assets/library.html#open/FinFet Source-Drain Parasitic Resistance Optimization by TCAD Simulation.pdf>)

**接上段**　前一节最后从鳍宽引起的静电控制和寄生代价选范围。末节重新列四个几何参数。先拿其中一个做反向核查。

- p3　Figure 6 · 鳍宽的两种判据。a 先找到 ΔRspa 对应曲线，再沿鳍宽从小到大看符号。b 对照 DC、AC 代理量，读出红色窗口。
- p3　Figure 5 · 侧墙厚度。同样用 a 看单一分量，b 看综合点，核对侧墙厚度箭头与横轴是否同向。

**可支持**　5.1–5.3 nm 是两类性能约束下的选择。单项电阻趋势应据图和定义另写。

**越界例**　因为结论选择窄鳍，所以减小鳍宽必然降低 Rspa，并且该窗口使寄生电阻最小。

**判断**　S2 把减小鳍宽列入降低 Rspa 的动作。前文 Fin width 段说窄鳍增加该项，图 a 的 ΔRspa 随宽度增大而下降，支持正文方向。S4 可保留数值窗口，不重复方向矛盾。

**自拟英文**　The DC and AC criteria favored a fin-width range of 5.1–5.3 nm in the simulated design space. This range reflects a trade-off between electrostatic control and parasitic resistance.

**迁移**　工艺优化图把单分量趋势和多目标选择分开。不要根据推荐参数位于坐标左侧就反推所有目标都随该参数下降。

## R32　TMAG · 2020　两种表征联用，具体比单一读数多知道什么？

[磁化翻转成像](<../assets/library.html#open/Imaging Magnetization Switching Induced by Spin-Orbit Torque in Perpendicularly Magnetized Ta-CoFeB Structure.pdf>)

**接上段**　上一节将同一时刻的电阻平台和磁畴对应起来。结尾以组合观测为贡献，再提出仍需分辨的相互作用。

- p4　Fig. 3 · 平台与同步成像。对齐 a 的 A–I 和 b 的序列。在同一反扫电流窗口找平台与多畴图像，避免任取两张外形相似的图。
- p4　Fig. 4 · 场强与扫描方向。保持同一读图顺序，分别改场强和方向，检查中间平台在哪一支出现。

**可支持**　同步成像给电学平台补上空间信息，多种相互作用如何共同造成它还需验证。

**越界例**　两种信号同时出现已经单独证明某一种相互作用是平台的唯一成因。

**判断**　S1 的主语是联合表征，S2 用 may stem from 标出解释，S3 指明要澄清的界面作用。最有价值的主张可以是多分辨了一个状态。

**自拟英文**　During the backward sweep at an in-plane field of +10 mT, the intermediate Hall plateau coincided with a multidomain configuration in the MOKE images. The concurrent measurements resolved a spatial feature that the Hall trace alone could not identify.

**迁移**　动态模型里，若相同输出可能对应多个状态，优先给能区分它们的第二个真实观测。内部激活图若没有独立观测，保留解释性措辞。

## R33　TMAG · 2024　理论能级与实验电压怎样才能放进同一段？

[负隧穿磁阻](<../assets/library.html#open/Interfacial Resonance States-Induced Negative Tunneling Magneto-Resistance in Orthogonally Magnetized CoFeB-MgO-CoFeB.pdf>)

**接上段**　前文用膜厚、偏置与角向响应约束解释。结尾把两类观测先并列，再接电子态计算，最后说两种表征为什么互补。

- p3　Fig. 2 · 厚度和偏置。按厚度区分高场响应与正负分量。读原文对分量出现和表观曲线变化的不同判据。
- p4　Fig. 3 · 角向响应。图注把 3 nm 时的角向对称转变放在 Vg ≤ −600 mV。先辨认这一句的主语。
- p4　Fig. 4 · 理论计算。先看计算图两轴的单位。能级相对费米能给出，采用的模拟厚度也要说明。

**可支持**　将角向对称转变、负分量和计算态的位置分别报告，再说明它们如何支持解释。

**越界例**　可以把 −600 mV、−800 mV 和 0.8 eV 合成一个直接实测的唯一阈值。

**判断**　S2 用 can be attributed to 指向候选机制，S3 并置 0.8 eV 与 Vg ≤ −800 mV。第三节和图注在不同观测下还出现约 −600 mV。需回原判据、器件和偏压定义，不能直接把这三个数作等量。

**自拟英文**　For the 3-nm barrier, the angular response changed from twofold to fourfold symmetry at gate biases of −600 mV or more negative. The calculated interface states provide a possible explanation for the bias dependence.

**迁移**　把实验阈值、模型参数和计算能级分别落到带单位的句子，再写它们的对应关系。若映射依赖模型假设，明确该假设。
