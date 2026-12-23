# 第三部分逐句对读　另九篇通讯样本

[第三部分的句法与仿写](section-three.md) · [图文重点](section-three-focus.md) · [期刊段落](section-three-journals.md) · [会议段落](section-three-conferences.md) · [Chang He 六篇](sentence-three-he.md)

按论文、段落和句子在段内的顺序读。第一列定位句子开始的页栏，第二列为句首片段，合并断词、上下标和行间空格。第三列是为教学压缩的英语句法提示，省略细节，有时调整语态。第四列给写作解读与迁移时的提醒。原文时态、从句、数值一律回 PDF 核查。公式引导语连同公式及 where 的说明一起算，分号连接的分句不拆。R10 段首行内短标题与首句合读。R04 的乘点不作句号。

## R04　JEDS · 2022　射频器件建模

[III. Model Description and Discussion](<../assets/library.html#open/Cryogenic CMOS RF Device Modeling for Scalable Quantum Computer Design.pdf>)

第二节校准并去嵌，拿到待解释的直流与射频数据。第三节按等效电路拆开内外参数，各自验证后再回到频率和复响应。

### P1 · p2右→3左

由低频端口量切到 GHz 下的版图寄生，先给全图。

引 Fig. 4a。 〔图表页 p3〕 从待解释的频段变化推出为何要加寄生。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | When MOSFETs operate in the low-frequency | When …, … are dictated by … | 以低频情形限定本征量的解释范围。 |
| S2 · p2右 | On the other hand, as the working | As frequency enters …, … bring … | 切到 GHz，列出寄生影响哪些可测特性。 |
| S3 · p3左 | In this regard, the equivalent circuit | In this regard, the circuit … | 把频段差异落实到等效图及其自变量。 |

### P2 · p3左 A

复述已有低温直流模型和实现，限定以下回顾范围。

承 Fig. 4a。 〔图表页 p3〕 明确复用的基础，给新增射频项留位置。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Considering that the DC characterizations of MOSFETs | Considering …, we investigated … | 先点三项关键量，再说明既有工作已做到哪。 |
| S2 · p3左 | Following the same device physics principle | Following …, we recapture … | 用回顾动词区分背景模型和新增工作。 |

### P3 · p3左→3右 A

从冻结、耗尽区展宽写到有效几何和阈值，补零体偏条件和共享系数。

引 Fig. 4a/b。 〔图表页 p3〕 多个器件共用参数的拟合比单条拟合更能说明可迁移范围。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Firstly, because the carrier freeze-out effect | Because …, … would broaden … | 从冻结经电离率到耗尽区，因果链落到几何。 |
| S2 · p3右 | Consequently, such temperature-driven gate geometry effect | Consequently, … | 把有效几何改变量收进公式，顺带释参。 |
| S3 · p3右 | Since the Source and Body terminals | Since …, … | 说明端口边界，隔离能带项。 |
| S4 · p3右 | By using the same fitting parameters | By using …, consistency … attests … | 先固定系数再说吻合，强调跨器件约束。 |

### P4 · p3右→4左 A

建立迁移率组合关系，解释长短沟道的主导散射差异。

引 Fig. 4c。 〔图表页 p3〕 借尺寸差异检验机制。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | In view of the effective channel | In view of …, … | 点名新物理量，公式后解释限制项。 |
| S2 · p4左 | As shown in Fig. 4c, the dominant | As shown …, … | 把主导散射落到两类沟道的不同表现。 |

### P5 · p4左 A

为 SS 饱和引入有效温度，指出多个器件的特征温度约 40 K。

引 Fig. 4d 插图。 〔图表页 p3〕 让共用尺度成为模型解释的依据。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | Besides, in order to describe the saturation | In order to describe …, … | 让低温饱和现象先于有效温度参数出现。 |
| S2 · p4左 | It is worth mentioning that the fitted | The fitted T₀ … suggests … | 用共同转折尺度支持机制，suggests 留出解释空间。 |

### P6 · p4左 A

把各项写回代码，再用跨导检验直流模型。

引 Table 1、Fig. 5。 〔图表页 p4〕 先确认内核，后续寄生提取才有起点。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | After detailing the physical origins of the above | After detailing …, … | 把前几段汇入模型代码与参数表。 |
| S2 · p4左 | Consequently, the modified cryogenic intrinsic compact | Consequently, the model … | 用跨导检验多个修正项的联合表现。 |

### P7 · p4左→4右 B

回到全图列出寄生支路，并说明哪些端电阻在静态拟合中已计入。

引 Fig. 4a。 〔图表页 p3〕 主动交代重复计入的风险。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | On the basis of Fig. 4a | On the basis of …, … contain … | 返回总图列电阻和电容，安排下面的阅读顺序。 |
| S2 · p4右 | At the same time, we need | At the same time, … | 点明静态曲线已包含的电阻，避免重复归因。 |

### P8 · p4右→5左 B

从 Cold-FET 提取到栅、端电阻，说明如何确定各温度参数，用工艺材料解释趋势。

引 Fig. 6a–c。 〔图表页 p4〕 将提取路径、导纳核对与材料解释分开。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | Subsequently, we have adopted the Cold-FET | We have adopted … | 给提取法及目标量。 |
| S2 · p4右 | Guided by the standard process flow | Guided by …, … | 交代依据和等效简化。 |
| S3 · p4右 | Next, the gate electrode resistance Rg,ext | Next, resistance … | 把第一项提取定位到 a 图。 |
| S4 · p4右 | The accurate extraction of the parasitic | Extraction … | 转向端电阻及输入导纳的检验。 |
| S5 · p5左 | Here, it is noted that the Z-parameters | Here, … Z-parameters … | 补测量约束与多偏置条件。 |
| S6 · p5左 | Therefore, the amplitudes of Rg,ext, Rd,ext | Therefore, amplitudes … | 明确每个温度分别求得什么。 |
| S7 · p5左 | Meanwhile, according to the HLMC 40-nm | According to …, … lead to … | 用具体材料解释 c 图随温趋势。 |

### P9 · p5左 B

用二阶温度修正，限制系数依赖项，回看阻抗。

引 Fig. 6d。 〔图表页 p4〕 用可测的频率响应检查经验简化。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | Accordingly, an empirical second-order polynomial temperature-correction | Accordingly, a term has been introduced … | 以观察为由加入经验项，把材料系数约束和阻抗验证接在式后。 |

### P10 · p5左 B

说明外部电容提取，给出温度和频率范围及变化上界。

引 Fig. 7。 〔图表页 p5〕 变化小于 5% 也是理由，说明哪些项可近似不变。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | In addition to resistances, the extrinsic | In addition to …, capacitors … | 切换参数类别，给相应提取依据。 |
| S2 · p5左 | These gate-related capacitors, along with relevant | These … exhibit … | 用数值界和两个范围定义何谓可忽略。 |

### P11 · p5左→5右 B

由输出耦合说明为何单独提取衬底电阻，给偏置、频段、趋势及可能原因。

引 Fig. 8a 红三角。 〔图表页 p5〕 同一修正形式复用到另一支路。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | Moreover, considering the substrate components of the nano-scale | Considering …, resistance … is modeled … | 先说明影响 Y22 的原因再给简化网络。 |
| S2 · p5左 | Experimentally, this parameter can be converted | Experimentally, … can be converted … | 给换算方式、偏置和有效频段。 |
| S3 · p5右 | Fig. 8a (red triangles) discloses that the derived | Fig. 8a …, possibly … | 图中颜色定位数据，以 possibly 限定材料解释。 |
| S4 · p5右 | As a result, its temperature-dependent signature | As a result, … can be captured … | 复用前面的函数形式，说明共性。 |

### P12 · p5右 B

用专门结构测结电容，借不完全电离解释，再核对输出导纳。

引 Fig. 8、Table 2。 〔图表页 p5、p6〕 分项参数表与响应图互相校验。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5右 | Similarly, the diffusion-type Cjs and Cjd | Similarly, … | 紧接衬底项，引出专用试验结构。 |
| S2 · p5右 | Owning to the incomplete ionization of dopants | Owing to …, … | 从不完全电离解释结电容的温度关系。 |
| S3 · p5右 | Consequently, as emphasized in Fig. 8 | Consequently, … | 将局部修正回接到输出导纳及参数表。 |

### P13 · p5右→6右 C

合并直流和射频项，定义截止频率，固定宽度和栅指数量读不同栅长的温度增益，回到过驱动和跨导。

引 Fig. 9a/b、Fig. 5。 〔图表页 p6、p4〕 40 nm 器件由 298 到 6 K 增长 28%，更长沟道不超过 20%。这是尺寸和温度比较。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5右 | After combining the aforementioned DC/RF electrical | After combining …, we … | 合并内外项后才引入整体指标。 |
| S2 · p5右 | Specifically, the amplitude of ft extrapolated | Specifically, … extrapolated from … | 交代截点定义，再读与两个变量的关系。 |
| S3 · p5右 | Recall the explicit expression ft as [33] | Recall …, where … | 用公式连接跨导和电阻，回图核对增益。 |
| S4 · p6左 | More importantly, the visualized ft-T evolution | The trend shows …, whereas … | 控制宽度与栅指数量，用两种栅长的增幅显示差异。 |
| S5 · p6左 | In fact, since the low-temperature depletion | Since …, … | 回到耗尽区与阈值漂移解释为何短沟道更显著。 |
| S6 · p6右 | Under such circumstances, the increased voltage | The increased … would yield … | 沿余量、跨导推回最大截止频率比。 |

### P14 · p6右 D

把模型推到 6 K，先看四种器件的散射参数，再按极性和温度看复平面。

引 Fig. 10、Fig. 11。 〔图表页 p6、p7〕 以同组参数跨器件的幅度与复响应结束，界定适用域。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6右 | Finally, by further incorporating the quantified | By incorporating …, we extended … | 收拢模型项，报温度下界。 |
| S2 · p6右 | As illustrated in Fig. 10, by applying | By applying …, … are consistent … | 用单组核心参数对四种器件核对幅值。 |
| S3 · p6右 | Likewise, Fig. 11 confirms that the Smith | Likewise, Fig. 11 confirms … | 换表示方式，再核对两种极性和三个温度。 |


## R13　EDL · 2020　低温栅几何效应

[III. Model Description and Discussion](<../assets/library.html#open/Temperature-Driven Gate Geometry Effects in Nanoscale Cryogenic MOSFETs.pdf>)

第二节给出电流分组和几何相关的阈值漂移。第三节按这两个现象的顺序解释，先回看旧图，再画新模型。

### P1 · p2右

由低场电流回推迁移率，先给降温效应，再给短沟道例外。

引 Fig. 2、Fig. 2e 插图。 〔图表页 p2〕 例外决定下一段公式需容纳什么。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | Given the results presented in Fig. 2 | Given …, we … | 直接指回第二节图，提取低场电流与迁移率的关系。 |
| S2 · p2右 | When the transistor is cooled down | When …, both … | 先写共同的温度机制。 |
| S3 · p2右 | In the meanwhile, the measured mobility | Meanwhile, measured mobility … | 举最短窄器件的反常表现，引出弹道限制。 |

### P2 · p2右→3左

按 Matthiessen 规则合并限制项，返回实测分组。

引 Fig. 2e 插图。 〔图表页 p2〕 用第二节的现象验收模型。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | Subsequently, following Matthiessen’s rule that includes | Following …, … | 以组合规则引公式，接着说明每个分量的物理来源。 |
| S2 · p3左 | As demonstrated in the inset of Fig. 2e | Fitted … match …, thus … | 回到插图，用拟合解释两组电流为何分开。 |

### P3 · p3左

从窄宽效应入手，按耗尽层变化、有效宽度、正阈值项写。

引 Fig. 2c/d、Fig. 3a/b。 〔图表页 p2〕 将几何量与修正符号相连。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Next, regarding the size-dependent threshold voltage | Regarding …, … | 改换待解释量，先说冻结与耗尽宽度。 |
| S2 · p3左 | Consequently, the expansion of the depletion | Expansion … | 把电学变化落到图示的有效尺寸。 |
| S3 · p3左 | According to the calculated ΔWDmax | According to …, … | 由计算曲线说明窄宽器件为何更敏感。 |
| S4 · p3左 | The quantitative formula follows: ΔVth1 | The formula follows … | 把正项写成式，并就地定义修正量。 |

### P4 · p3左

用同一耗尽层变化引出短沟道项，说明为何符号相反。

引 Fig. 3b。 〔图表页 p2〕 镜像写法便于理解补偿。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Likewise, the same low-temperature depletion region | Likewise, the same … | 保持物理起点，换到沟道长度。 |
| S2 · p3左 | Shrinking the effective channel length L’ | Shrinking … | 用几何收缩解释栅下电荷变化。 |
| S3 · p3左 | Accordingly, this would result in a negative | This would result in … | 在给公式前点明负号来由。 |

### P5 · p3左→3右

合并两项，分别解释窄长与宽短器件的极值和饱和，最后列参数复用范围。

引 Fig. 3，重点 3c。 〔图表页 p2〕 同一 40LP 工艺内按沟道类别复用。Fig. 4 属下一节的讨论。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Consequently, using the generic size-dependent subthreshold | Using … enables … | 合并模型先回答能覆盖哪些器件。 |
| S2 · p3左 | Here, the Vth0(T ) = VFB(T)+2φfp(T | Here, … represent … | 区分能带底项和两项几何权重。 |
| S3 · p3左 | For instance, ΔVth reaches its maximum | For instance, … reaches … | 报窄长极端值及温度，说明哪一项占优。 |
| S4 · p3左 | On the contrary, ΔVth1 and ΔVth2 | Terms … compensate … | 换成宽短样品，说明低于 40 K 的饱和。 |
| S5 · p3左 | Moreover, we also find that the model | Fittings … give … | 列出跨极性复用和按长短沟道变化的系数。 |


## R14　EDL · 2026　底钉扎 VCMA-MRAM

[III. VCMA Coefficient Characterization and Switching Performance Evaluation](<../assets/library.html#open/12-in Bottom-Pinned VCMA-MRAM Devices With 0.6 ns Switching Speed- 30 fJ-bit Write Energy- and 1014 Endurance.pdf>)

第二节报告全片静态分布与对称性。第三节先检验偏置影响，再把系数转换成速度、耐久与写错率。

### P1 · p2右

从操作能量引出系数，扫偏置、拟合概率曲线并观察双向对称性。

引 Fig. 3a/b。 〔图表页 p2〕 将上一节静态对称性变成动态检验。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | The operation energy of VC-MTJ is mainly | Energy … is determined by … | 用目标指标说明为何测这个系数。 |
| S2 · p2右 | Experimentally, ξ can be obtained by fitting | Experimentally, … can be obtained … | 马上交代间接提取方式。 |
| S3 · p2右 | In particular, by varying the bias | By varying …, … | 先给扫参动作，再给响应幅度。 |
| S4 · p2右 | Subsequently, the VCMA coefficient ξ was derived | Subsequently, … was … | 引入概率模型并解释参数。 |
| S5 · p2右 | As shown in Fig. 3b, symmetric | As shown …, symmetric … | 从拟合转到两种方向的对称性。 |

### P2 · p3左

先由偏移量检验杂散场，再给系数、既有值、稳定因子和跨裸片分布。

引 Fig. 3c/d，承 3b。 〔图表页 p2〕 较文献 [13] 高 36.7% 是特定系数对比。均值与离散度另报排除两点的条件。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | The negligible switching offset verifies the effectiveness | The negligible offset verifies … | 回到第二节的杂散场问题。 |
| S2 · p3左 | By fitting the PSW, ξ = | By fitting …, … was obtained, which … | 绝对值、单位、相对文献增幅同句。 |
| S3 · p3左 | This improvement is attributed to the optimized | This improvement is attributed to … | 回指改进，再提出结构解释。 |
| S4 · p3左 | The thermal stability factor ∆was also | The factor … was also obtained … | 同一组拟合提取第二个量。 |
| S5 · p3左 | As depicted in Fig. 3c, the default | As depicted …, … | 报零偏点及随压变化。 |
| S6 · p3左 | The corresponding thermally activated switching probability | The corresponding probability … | 把稳定因子换成使用者关心的概率。 |
| S7 · p3左 | At 300 K, this yields pth | At …, this yields … | 带温度与时间尺度读出估计值。 |
| S8 · p3左 | Furthermore, die-to-die variation of the VCMA | Furthermore, … variation … | 从单点转向跨裸片分布。 |
| S9 · p3左 | Excluding two outliers at (0,0) and (0,2) | Excluding …, … | 先列排除点，再给均值和标准差。 |

### P3 · p3左→3右

画脉冲幅宽概率面，取工作点，比较正反向。接着交代外场需求、速度离散和改进方向。

引 Fig. 4(a/b)。 〔图表页 p3〕 0.6 ns 绑定 2.4 V 和 25 mT。最佳点与器件间波动并列。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | With the large VCMA coefficient, voltage-driven | With …, switching … | 用上一段系数引出动态测试。 |
| S2 · p3左 | Fig. 4(a) presents the 2D mapping | Fig. 4(a) presents … | 点明二维坐标和双向翻转。 |
| S3 · p3左 | Intriguingly, it is seen that either | Either … or … | 分别解释沿两条轴移动的影响。 |
| S4 · p3左 | On this basis, an optimal switching | On this basis, … is achieved at … | 从概率图选点，时间紧跟电压和场。 |
| S5 · p3左 | Moreover, the nearly identical AP-to-P and P-to-AP | Nearly identical … | 用两向一致性回扣器件对称。 |
| S6 · p3左 | While the present device requires an externally | While …, … is preferred … | 说明现有外场条件与使用需求。 |
| S7 · p3左 | Although several possible approaches have been | Although …, … remains … | 列出已有途径后界定未解问题。 |
| S8 · p3右 | At the same time, while the VCMA | While …, speed … exhibits … | 把最佳时间和跨器件标准差分开写。 |
| S9 · p3右 | Therefore, future work will focus on | Future work will focus on … | 从波动来源推出后续工艺目标。 |

### P4 · p3右

说明耐久测试应力，核对两态电阻随循环变化，再看写错误率。

引 Fig. 4c/d。 〔图表页 p3〕 与既有循环数比较时同步列脉冲条件，最低写错率另有磁场。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | Beyond switching performance, the endurance of our | Beyond …, endurance … | 换评价维度，明确用电阻追踪循环。 |
| S2 · p3右 | The measurements were performed at room | Measurements were performed … | 给测试环境和脉冲选择理由。 |
| S3 · p3右 | The applied 3 ns pulses impose | Pulses impose … | 说明应力为什么使估计偏保守。 |
| S4 · p3右 | Strikingly, both RP and RAP remain | Both … remain … after … | 给循环、脉冲和既有基准的数量级差。 |
| S5 · p3右 | This endurance stems from the thick | This endurance stems from … | 给出厚势垒与损伤之间的机制解释。 |
| S6 · p3右 | To further assess the switching reliability | To further assess …, we measured … | 由耐久另开写错率问题。 |
| S7 · p3右 | As highlighted in Fig. 4d, the minimum | The minimum … under … | 用明确场强限定最低平均值。 |


## R15　JSSC · 2026　免校准级联锁相环

[III. TF Modeling and Verification](<../assets/library.html#open/A -251.4-dB FoM Calibration-Free Fractional-N Cascaded PLL With Wideband Oversampling Noise-and-Spur Cancellation.pdf>)

第二节提出并行抵消通路。第三节逐项推到输出，再让增益、电阻和相位偏离理想值，给第四节版图与电路设计可用的容差。

### P1 · p3右

承接 P-OSNSC，限定传递函数、相噪与 PVT。

无新图。 把架构主张改为可检验的问题。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | Inspired by the P-OSNSC strategy, this section | Inspired by …, this section … | 一句承接方案，同时给出理论任务和非理想检验范围。 |

### P2 · p3右→4左 A

先求振荡器噪声到输出的传递函数，区分主路和抵消路径，解释理想匹配及环路稳定性。

引 Fig. 5，配式 (1)–(2)。 〔图表页 p3〕 把可抵消的条件放在验证之前。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | Following the linearized noise flow diagram | Following …, … | 从噪声流图圈定输入、输出和待求量。 |
| S2 · p3右 | It is given by HRVCO, OUT | It is given by …, where … | 公式紧接变量定义及电阻权重。 |
| S3 · p4左 | From (1), it is found that HRVCO,OUT(s) | From (1), … | 把代数式还原成两条信号路径。 |
| S4 · p4左 | Intriguingly, it can be clearly observed | It can be … that … | 从结构读出宽带抵消条件。 |
| S5 · p4左 | Besides, we need to point out | By implementing …, … prevents … | 解释独立通路为何不改变原环路极零点。 |

### P3 · p4左 A

用同样方式处理其余一级等效噪声，写出匹配时的共同零点条件。

承 Fig. 5，式 (3)–(4)。 〔图表页 p3〕 说明同一机制还能覆盖哪一项。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | Concurrently, in view of the total | In view of …, … | 沿同一输出换噪声源，显式给增益失配项。 |
| S2 · p4左 | Benefiting from the unitary oversampling gain | Benefiting from …, … if … | 落到式 (4) 的理想匹配条件。 |

### P4 · p4左 A

一句合并两种噪声对输出的影响。

无新图。 给后面的仿真设置验收项。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | As a result, our proposed cancellation | As a result, the mechanism … | 合并两次推导，声明后文要验证的共同结果。 |

### P5 · p4左→4右 A

给仿真平台、两相和匹配前提，依次检查带内噪声与注入纹波的杂散，末句指出实际增益会变化。

引 Fig. 6、Fig. 7，含 c/d。 〔图表页 p4〕 约 60 dB 对应理想匹配仿真，段尾引出非理想。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | Consistent with aforementioned NTF analysis, we | Consistent with …, … | 从解析转向仿真台，检查不同角。 |
| S2 · p4右 | Here, the first-stage RO, the P-OSNSC | Here, … are implemented … | 给器件级实现、工艺与工作频率。 |
| S3 · p4右 | As depicted in Fig. 6, the RO-based | As depicted …, … | 把仿真台落实到具体电路。 |
| S4 · p4右 | In our simulation with twophase cancellation | In our simulation, … are assumed … | 报两相与电阻匹配假设。 |
| S5 · p4右 | From the PSS + Pnoise simulation | From …, enabling … achieves … | 先说明通路开关，再报带内深度和对象。 |
| S6 · p4右 | Even with a voltage ripple | Even with … injected … | 加已知纹波，把结论扩到杂散。 |
| S7 · p4右 | Similar spur suppression is also observed | Similar … across … | 换频偏检查带宽。 |
| S8 · p4右 | Besides, it is noted that such | Such … can be … where … | 将大幅度抑制绑定理想增益条件。 |
| S9 · p4右 | In practice, however, the gain of the XOR-based | In practice, … varies with … | 保留失配问题，下一段从鉴相器入手。 |

### P6 · p4右→5左 A

用鉴相器特性解释相位工作点差异，再写时延导致的相关性下降。

引 Fig. 8，回引 Fig. 7，配式 (5)。 〔图表页 p5、p4〕 把退化追到可调变量。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | The input/output characteristic of the XOR-based | Characteristics … are shown … | 引实际输入输出曲线和角落。 |
| S2 · p4右 | In our simulation, the input phase | In our simulation, … while … | 并列两路相位工作区。 |
| S3 · p5左 | Collectively, this difference leads to a gain | This difference leads to … | 把工作点差异接回频谱退化。 |
| S4 · p5左 | In addition, the correlation of noise | In addition, correlation … | 补高频下时延造成的相关性问题。 |
| S5 · p5左 | By taking this factor into consideration | By taking … into consideration … | 将观察写回修正表达式。 |

### P7 · p5左 A

固定 100 MHz 频偏，说明小延时下仍有的深度，再交代模拟覆盖与文献频带。

引 Fig. 7(a/b)。 〔图表页 p4〕 是否低于整机噪底与带宽扩展倍数各用各的参照。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | Consequently, given a fixed offset frequency | Given …, … as long as … | 固定频偏，用条件从句限定 30–40 dB。 |
| S2 · p5左 | Nevertheless, the reduced 30–40-dB cancellation depth | The reduced depth … | 由理想值的下降切换到噪底是否达标。 |
| S3 · p5左 | Consequently, our method manages to achieve | Our method … over … | 并列仿真频带与引文窗口，说明倍数依据。 |

### P8 · p5左→5右 A

追踪参考噪声、第二级滤波和剩余主导源。

承 Fig. 5，配式 (6)–(7)。 〔图表页 p3〕 补检查抵消路径是否放大其他噪声。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | In addition to these above two | In addition to …, … is given by … | 补算参考输入到输出的传递。 |
| S2 · p5左 | Here, it is worth mentioning that although | Although …, its impact … | 先报参考项加倍，再说明滤波条件。 |
| S3 · p5右 | Consequently, by applying the proposed P-OSNSC | By applying …, … | 总结前级噪声的作用。 |
| S4 · p5右 | Furthermore, the PD2 and MMD can be designed | PD2 and MMD can … | 把设计余地与耗电投入联系。 |
| S5 · p5右 | As a result, the dominant noise | The dominant sources … | 收束到剩余主导源，结束 A。 |

### P9 · p5右 B

从静态电阻失配开始，先检验系统噪声，再反推目标深度要求。

引 Fig. 9。 〔图表页 p5〕 系统指标仍达标与实现 40 dB 所需小于 1% 的匹配分开写。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5右 | This section aims to validate the proposed | This section aims to … | 重置任务为非理想稳健性。 |
| S2 · p5右 | Based on the circuit architecture, it | One factor … is … | 从架构挑出首个误差来源。 |
| S3 · p5右 | To quantify this effect, we investigate | To quantify …, we investigate … | 给失配扫描点，零失配作参照。 |
| S4 · p5右 | The simulation results presented in Fig. 9 | Results … reveal that even … | 先读系统噪声是否过线。 |
| S5 · p5右 | To match the 40-dB reduction goal | To match …, … is required … | 再反推更高目标对布局精度的要求。 |

### P10 · p5右→6左 B

逐层看温度系数对鉴相增益、复合增益、深度与工艺角的影响。

引 Fig. 10a–d。 〔图表页 p6〕 先分离敏感项再推回 TCR 门槛，保留工艺角预测的身份。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5右 | In addition to static resistance mismatch | In addition to …, … can … | 从静态差转到温度系数差。 |
| S2 · p5右 | In this regard, we subsequently investigate | We investigate … under … | 先定义四组 TCR。 |
| S3 · p5右 | As summarized in Fig. 10(a), KPD | KPD exhibits … | 给鉴相增益漂移上界和全温区。 |
| S4 · p5右 | In fact, considering that KPD is determined | Considering …, … | 解释为何单个鉴相器不敏感。 |
| S5 · p6左 | By contrast, Fig. 10(b) shows that the temperature-dependent | By contrast, Fig. 10(b) shows … | 将主语换成复合增益，定位敏感环节。 |
| S6 · p6左 | For instance, this composite gain varies | For instance, … varies … | 同温区比较两个 TCR 档。 |
| S7 · p6左 | Yet, this variation is much smaller | Yet, … relative to … | 用原始电阻变化作同条件参照。 |
| S8 · p6左 | Such an attenuation behavior arises because | Such … arises because … | 回到式 (2) 解释平均效应。 |
| S9 · p6左 | Therefore, the above analysis implies that the cancellation | Analysis implies … | 拆开敏感来源和减弱机制。 |
| S10 · p6左 | Accordingly, Fig. 10(c) presents the simulated | Accordingly, Fig. 10(c) presents … | 从中间量返回最终深度。 |
| S11 · p6左 | Our results indicate that limiting the resistor | Limiting … can preserve … | 把仿真结果译成 30 dB 对应的设计约束。 |
| S12 · p6左 | Considering that the poly resistors used | Considering …, … is projected … | 代入实际多晶硅电阻，保留预测语气。 |
| S13 · p6左 | Moreover, because both the cancellation path | Because both paths … | 补同源漂移的相关性。 |
| S14 · p6左 | This correlation validates the robustness of the proposed | This correlation validates … | 回扣本小节的 PVT 鲁棒性问题。 |

### P11 · p6左→6右 B

单独扫路径时延，报最坏点与带内、带外深度，再给布线约束。

引 Fig. 11。 〔图表页 p6〕 沿用噪底基准，两个频域范围分别给数。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6左 | In addition to resistor mismatch, the phase | In addition to …, phase … | 另开一条误差来源。 |
| S2 · p6左 | In particular, the phase errors can be represented | Errors can be represented as … | 把相位误差换成可扫的延时。 |
| S3 · p6右 | To evaluate the impact of such | To evaluate …, we … | 给时延范围和受控条件。 |
| S4 · p6右 | The results, depicted in Fig. 11 | Results … demonstrate … | 报带内噪声区间并重申目标。 |
| S5 · p6右 | Furthermore, even with ∆t = 500 | Even with …, … still … | 最坏延时下分开写带内和 100 MHz。 |
| S6 · p6右 | In practice, with advanced CMOS technologies | In practice, … can be achieved … | 落到时钟布线与匹配。 |

### P12 · p6右→7左 B

汇总与三项既有方案的深度、功耗代价、校准和带宽，带到电路实现。

引 Table I。 〔图表页 p6〕 条件化比较仿真与文献。在此处不提前引用后续芯片实测。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6右 | As a summary of this section | Table I provides … | 声明比较对象与范围。 |
| S2 · p6右 | Notably, our design achieves the best | Design achieves … with … while … | 把抵消深度、功耗代价、免校准、带宽并列。 |
| S3 · p6右 | More importantly, the P-OSNSC path is accomplished | The path is accomplished using … | 最后给出简单实现依据，衔接下一节。 |


## R17　MWSCAS · 2026　低温宽带放大器

[III. Proposed Cryo-LNA Circuit Design](<../assets/library.html#open/A 1.08 mW 0.1 MHz-2.5 GHz Wideband Cryogenic SiGe LNA With 1.54-6 K Noise Temperature for SNSPD Readout.pdf>)

第二节把低温测量写回器件模型，本节解释设计者据此怎样给增益、带宽和保护分配电路。性能验证在第四节。

### P1 · p2右 A

先给两级结构，再由增益目标解释级数、独立偏置和尺寸差异。

引 Fig. 3。 〔图表页 p2〕 逐一指明可调端和功能，20 dB 是目标。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | The proposed cryo-LNA is implemented in a 130 | The LNA is implemented … | 用实现与图号快速定位两级电路。 |
| S2 · p2右 | To achieve an over 20 dB | To achieve …, … | 用目标增益解释级数和工艺余量。 |
| S3 · p2右 | Meanwhile, independent bias ports (VB1/VC1 and VB2/VC2) | Independent ports … | 新增自由度对应独立功率调节。 |
| S4 · p2右 | Besides, the HBT dimensions are strategically | Dimensions … | 用器件尺寸区分两级职责。 |

### P2 · p2右 A

从瞬态带宽引出电感峰化，依次说明输入反馈与级间网络。

承 Fig. 3。 〔图表页 p2〕 分清各元件负责的匹配、增益与平坦度。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | In view of the transient bandwidth | In view of …, … | 由瞬态需求引出峰化。 |
| S2 · p2右 | In the first stage, a shunt | In the first stage, … | 沿信号流先解释输入反馈。 |
| S3 · p2右 | Likewise, the interstage transfer is realized | Likewise, … is realized … | 换到级间，列出网络组成。 |
| S4 · p2右 | In this configuration, the series inductance | In this configuration, … | 指定电感作用及目标频段。 |

### P3 · p2右→3左 B

将 ESD 视作输入支路，分出容性与耗散影响，给补偿元件和噪声限制。

引 Fig. 3。 〔图表页 p2〕 主动说明加保护的代价，给后文 S 参数和噪声验证问题。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | In practical cryogenic deployment, ESD robustness | In practical …, … need … | 把封装使用环境引入设计约束。 |
| S2 · p2右 | In our cryo-LNA RF small-signal | In … analysis, … | 将保护器件化为小信号支路。 |
| S3 · p3左 | In this regard, the dominant capacitive | The capacitive component … | 给电容来源。 |
| S4 · p3左 | This shunt capacitance is included in the first-stage | This capacitance is included … | 说明怎样纳入输入匹配。 |
| S5 · p3左 | Meanwhile, a 0.38 nH input micro-inductor | Meanwhile, … inductor … | 给补偿量和目的。 |
| S6 · p3左 | On the other hand, the dissipative | The dissipative term … | 切换到耗散等效。 |
| S7 · p3左 | Since this resistive path directly contributes | Since … contributes …, … | 用热噪声说明 4 K 下为何仍须关注。 |

### P4 · p3左 B

分两级交代负载，前级展宽，后级面向输出匹配与振铃。

承 Fig. 3。 〔图表页 p2〕 不加额外直流功耗是该峰化手段的设计理由，整机功耗需另测。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | In addition, the inevitable variation of passive | Variation … requires … | 说明为何要联调负载与输出驱动。 |
| S2 · p3左 | Accordingly, the first-stage load uses a 270 | The first-stage load uses … | 给元件值和无额外直流功耗的理由。 |
| S3 · p3左 | At the second-stage output, a 66 | At the second-stage output, … | 按同样顺序写输出反射与振铃。 |


## R22　TCAS-II · 2024　MRAM 动态偏置

[III. Dynamic Bias Optimizer Circuit Design](<../assets/library.html#open/A Read Margin Enhancement Circuit With Dynamic Bias Optimization for MRAM.pdf>)

第二节已证明最佳偏置会移动。第三节回答怎样在运行中观察偏差并修正。结构图和时序图共用同一组节点名。

### P1 · p2右

概括参考电压如何跟踪最优值，给反馈链三个模块。

引 Fig. 5(a)。 〔图表页 p3〕 把静态极值改成动态目标。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | The schematic of the proposed DBO | The schematic … is illustrated … | 图号与目标操作一起出现。 |
| S2 · p2右 | In general, the DBO generates reference | The DBO generates … through … | 从最终目标回拆三块及反馈关系。 |

### P2 · p2右

写复制支路、电流相减、电压转换及隔离。

承 Fig. 5(a)。 〔图表页 p3〕 说明不可直接读的裕量怎样变成控制信号。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | Specifically, the margin extraction circuit is composed | The circuit consists of … | 先列读图需要的元件组。 |
| S2 · p2右 | To accurately replicate the cell current | To replicate …, … | 复现两态电流并给对应式。 |
| S3 · p2右 | MC1/A1 and MC2/A2 are shared with the clamping | … are shared with … | 指出阵列中复用的部分。 |
| S4 · p2右 | Meanwhile, the current mirror M1/M2 subtracts | The mirror subtracts … | 用主动动词写差分量来源。 |
| S5 · p2右 | Subsequently, IM is converted to VM | IM is converted to VM … | 给比例与信号换域。 |
| S6 · p2右 | Finally, a source follower isolates the TIA | A follower isolates … | 用隔离与驱动要求交给控制级。 |

### P3 · p2右→3左

写采样、存储、比较和粗细控制信号。

承 Fig. 5(a)。 〔图表页 p3〕 把裕量变化转成更新方向。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | Next, in view of the control | The block … | 切换模块并交代组成。 |
| S2 · p2右 | The output voltage VM from the margin | VM is sampled … as VS | 让上段输出成为本句输入。 |
| S3 · p2右 | The comparator compares VS and VM | The comparator compares … to … | 比较量和决定的方向同句。 |
| S4 · p3左 | Additionally, a COARSE flag, set by the FLIP | A flag … | 另说步长由谁选择。 |
| S5 · p3左 | In this regard, based on the FLIP | Based on …, … | 把两标志映射到泵控制端。 |

### P4 · p3左

说明电荷泵如何升降偏置，比较粗调和细调步长。

承 Fig. 5(a)。 〔图表页 p3〕 粗调快、细调稳的理由来自不同步长。数值性能另验。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Finally, a charge pump module updates | A charge pump updates … | 末级主语直接点出受控目标。 |
| S2 · p3左 | In this stage, a bias circuit | A bias circuit determines … | 先定义最小步长。 |
| S3 · p3左 | The current source M7/M8, enabled by UP_F | … provides …, while … | 对比两条上调支路，给 20 倍的尺寸依据。 |
| S4 · p3左 | Conversely, M11/M12, enabled by DN, pulls | Conversely, … pulls down … | 用反方向补齐动作。 |
| S5 · p3左 | Therefore, the combination of the coarse-fine | The combination … | 由步长分工推回上电时间。 |

### P5 · p3左

沿复位、加速、采样、越峰、翻向和细跟踪解释波形。

引 Fig. 5(b)，回指 Fig. 2(b)。 〔图表页 p3、p2〕 回扣上一节极值曲线，先示范能跟踪，再在下一节量化与固定偏置的差别。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Accompanying with the DBO circuit implementation | Waveforms … are visualized … | 从静态图换到动态过程。 |
| S2 · p3左 | Initially, VREF and all latches/flip-flops are reset | Initially, … are reset … | 列初始状态。 |
| S3 · p3左 | Once the DBO is activated, M7/M11 | Once …, … | 讲首次快速充电的开关。 |
| S4 · p3左 | Meanwhile, the sample/hold circuit samples VM | Meanwhile, … samples … at … | 明确采样边沿和持有量。 |
| S5 · p3左 | At the end of each hold | At the end …, … | 补判定时刻和输出标志。 |
| S6 · p3左 | In particular, as long as VREF | As long as …, … | 写接近极值时保持方向的条件。 |
| S7 · p3左 | On the other hand, when the read | When … crosses …, … | 回到 Fig. 2 解释越过最优点后的反转。 |
| S8 · p3左 | As a result, once the current | Once … becomes lower …, … | 让比较结果触发翻向，闭合跟踪。 |
| S9 · p3左 | It is noted that the first | The first … after … | 单独解释首次事件和精调切换。 |


## R30　CSTIC · 2023　FinFET 寄生电阻优化

[Analysis and Optimization](<../assets/library.html#open/FinFet Source-Drain Parasitic Resistance Optimization by TCAD Simulation.pdf>)

第二部分已把寄生电阻分到各区域。这里先统一漏电和评价方向，再依次改变四个工艺量。数值为文中仿真窗口。

### P1 · p2左→2右

列出四个旋钮，定义 Cgd0 越小越好和同漏电下饱和电流相对目标值越大越好。

无新图。 先定共同约束，防止用低电阻替代总性能。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | In this section, the effects of changing | Effects of … are analyzed … | 把四个变量和被影响的分量放在段首。 |
| S2 · p2左 | Additionally, a comprehensive analysis of the DC | An analysis … to determine … | 明确最终要找工艺窗口。 |
| S3 · p2左 | In this paper, the AC performance | AC … is characterized using … | 规定交流代理量及方向。 |
| S4 · p2左 | Under a unified benchmark of leakage | Under …, the ratio … | 先限定同漏电，再定义直流比值。 |
| S5 · p2左 | A larger ratio indicates better DC | A larger ratio indicates … | 解释怎样读后面每张图。 |

### P2 · p2右 Trench depth

从分阻趋势追溯外延与扩散，再引入电容代价，读出约 56 nm。

引 Figure 3(a/b)。 〔图表页 p2〕 a 解释电阻为何降，b 判断综合最优。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | The trend of the variation of each | The trend … is shown … | 从分阻图起笔。 |
| S2 · p2右 | A rise in trench depth can significantly | A rise … decreases … | 分别报显著量和近似不变量。 |
| S3 · p2右 | The trench is used for epi | The trench … determines … | 引入中间几何量。 |
| S4 · p2右 | Increasing the trench depth results in an increase | Increasing … results in … | 连接几何与扩散。 |
| S5 · p2右 | This leads to more carriers diffusing | This leads to … | 追到载流子与局部阻值。 |
| S6 · p2右 | At the same time, Rsd is significantly | At the same time, … | 并列解释另一分量。 |
| S7 · p2右 | Hence, a deeper trench is preferable | Hence, … is preferable … | 先给单目标判断。 |
| S8 · p2右 | Nonetheless, excessively increasing the trench depth | Excessively increasing … | 指出继续改变的电容代价。 |
| S9 · p2右 | Therefore, it is important to note | Therefore, … comprehensively … | 据此换回综合判据。 |
| S10 · p2右 | Figure 3(b) shows the variation curve | Figure 3(b) shows … | 交代第二幅图和扫描窗口。 |
| S11 · p2右 | It can be observed that the device | … suggesting that … | 由圈定区域读约值，保持局部口径。 |

### P3 · p2右→3左 Proximity

先定义距离，再左右对称地解释过近与过远的限制，读 8–8.5 nm。

引 Figure 4、4(b)。 〔图表页 p3〕 用区间报告两个约束共同允许的解。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | The proximity refers to the distance | Proximity refers to … | 先定义几何距离。 |
| S2 · p2右 | As shown in Figure 4, the proximity | As shown …, … | 指出约束来自扩散距离。 |
| S3 · p2右 | On the one hand, if the proximity | If … too small … | 讨论过近一侧的直流代价。 |
| S4 · p2右 | On the other hand, if the proximity | If … too … | 对称写过远时受影响的分阻。 |
| S5 · p3左 | As shown in Figure 4(b), the region | The region … indicates … | 回到综合图给区间。 |

### P4 · p3左 Spacer thickness

给材料和扫描范围，先拆电阻变化，再看电容增加，取约 7 nm。

引 Figure 5(a/b)。 〔图表页 p3〕 原文扩散与浓度因果措辞需复核，迁移权衡写法。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | The spacer material used in this paper | The material … is … | 先把材料固定。 |
| S2 · p3左 | As shown in Figure 5(a), the spacer | Thickness … has … | 点名受影响的寄生量。 |
| S3 · p3左 | Upon reducing the spacer thickness from 10nm | Upon reducing …, … declined … | 给扫描端点和每纳米变化。 |
| S4 · p3左 | The decrease of the spacer thickness | The decrease … will lead to … | 从厚度追到扩散。 |
| S5 · p3左 | Rspa decreases greatly due to the decrease | Rspa decreases … | 解释关键分量，原文浓度方向需查数据。 |
| S6 · p3左 | And Rsd is also decreased due | Rsd … while Rch … | 用 while 并列异向变化。 |
| S7 · p3左 | As shown in Figure 5(b), decreasing | Decreasing … also … | 将视角切到栅漏电容。 |
| S8 · p3左 | Upon careful consideration of tradeoffs, the optimal | Upon … tradeoffs, … | 综合两图读出折中点。 |

### P5 · p3左→3右 Fin width

缩窄可改善一项性能，同时增加寄生电阻，给 5.1–5.3 nm。

引 Figure 6。 〔图表页 p3〕 已有统一判据，末段三句即可。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | As shown in Figure 6, reducing | Reducing … improves … | 延续同一图序，直接给有利方向。 |
| S2 · p3右 | However, the narrow fin structure can lead | The narrow fin … can lead to … | 用具体分阻解释代价。 |
| S3 · p3右 | Taking all factors into consideration, the optimal | Taking … into consideration, … | 给可用范围，避免虚构唯一最优。 |


## R32　TMAG · 2020　磁化翻转成像

[III. Results and Discussion](<../assets/library.html#open/Imaging Magnetization Switching Induced by Spin-Orbit Torque in Perpendicularly Magnetized Ta-CoFeB Structure.pdf>)

第二节已经标定电阻符号与显微图像的关系。第三节从两种观测一致的状态转到它们发生分歧的条件，显示同步成像的增量信息。

### P1 · p2右→3左

先说面内场和电流方向，按正场、反场比较 Hall 回线和实时畴图，同时交代局部不对称。

引 Fig. 2a–c。 〔图表页 p3〕 先建强场下的参照，让后文异常可辨。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | For the SOT-induced magnetization switching measurements | For …, … | 先定电流与外场的关系。 |
| S2 · p2右 | In general, the conducting current within | In general, current … | 说明相邻磁层如何受到影响。 |
| S3 · p2右 | Accordingly, Fig. 2 shows the dc | Accordingly, Fig. 2 shows … | 从机理落到室温测量。 |
| S4 · p2右 | It is seen that when Bx | When …, … | 给正场数值及开关次序。 |
| S5 · p2右 | Such value corresponds to a current | Such value corresponds to … | 把电流归一为密度再和前作比。 |
| S6 · p3左 | In the meanwhile, we need to point | Different amplitudes … may imply … | 承认不对称，用 may 标记钉扎解释。 |
| S7 · p3左 | Concurrently, the realtime MOKE microscopy shown | Concurrently, microscopy … | 同一条件下补空间方向。 |
| S8 · p3左 | On the contrary, when Bx = | When …, … | 反转外场，按相同读法形成对照。 |

### P2 · p3左→3右

用自旋方向和有效场解释正反场切换顺序。

引 Fig. 2d，回读 2a/b。 〔图表页 p3〕 先说明正常路径，弱场偏离才有参照。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | In fact, the observations above manifest | Observations … manifest … | 用示意图归纳回线。 |
| S2 · p3左 | Specifically, given the negative nature of the spin | Given …, … | 按材料符号推出自旋极化方向。 |
| S3 · p3左 | Therefore, the effective spin-orbit field BSO | Therefore, the field … | 用正反场预言回扣两个面板。 |

### P3 · p3右→4右

换弱场后，回线出现中间平台。按电流节点比图像与电阻并检查旋转样品。

引 Fig. 3a/b。 〔图表页 p4〕 电阻暗示 +6 mA 已翻转，全区域图像到 +7 mA 才均匀。优势是看见电学单读数遗漏的区域。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | Strikingly, when the initial in-plane magnetic | When …, … | 换到弱场，先说明出现新行为。 |
| S2 · p3右 | While the current-drive magnetization reversal process | While …, … | 提示两种读出间出现差别。 |
| S3 · p3右 | In particular, instead of the direct | An intermediate state … appears … | 给平台电流范围和图中字母。 |
| S4 · p3右 | In addition, it is noted that by rotating | By rotating …, … | 增加旋转对照，检验不对称来源。 |
| S5 · p3右 | Correspondingly, the MOKE pattern constantly discloses | Correspondingly, the pattern … | 同阶段转读磁畴。 |
| S6 · p3右 | Here, each picture presented in Fig. 3(b) | Each picture … | 说明取像条件，使时间配对可信。 |
| S7 · p3右 | In addition, we need to point | Although …, … | 点明相同电阻下仍存的空间结构。 |
| S8 · p4左 | Likewise, the MOKE image identifies that a positive | The image identifies … in contrast to … | 给全片与电学判据的临界电流差。 |
| S9 · p4左 | Therefore, the above non-trivial discrepancies suggest | The discrepancy … | 将差异转为联合测量的价值。 |

### P4 · p4右→5左

改变面内场和初态，比较哪一方向保留平台，报临界电流变化。

引 Fig. 3a、Fig. 4a、Fig. 2。 〔图表页 p4、p3〕 把单一例图变成扫场可复核的规律。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | Hence, to explore the influence of the external | To explore …, … | 增加场强与初态组合。 |
| S2 · p4右 | Similar to Fig. 3(a) [recaptured as Fig. 4(a)] | Similar to …, all data … while … | 先报跨条件共性，再分两个扫向。 |
| S3 · p5左 | In the meantime, the applied current | The critical current … increases … | 补起止值和约 25% 的相对变化。 |

### P5 · p5左→5右

用畴间距估算相互作用，解释强弱场与手性，回到平台图像，说明还需更多样品。

引 Figs. 2c、3b。 〔图表页 p3、p4〕 把观察、解释和待验证范围分层。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | To understand the underlying physics of the observed | To understand …, … | 从现象切到畴结构假说。 |
| S2 · p5左 | As a result, the competition between | Competition … | 借两张图对照竞争结果。 |
| S3 · p5左 | Subsequently, after the charge current is applied | After …, … | 沿加电流后的过程列作用来源。 |
| S4 · p5左 | Based on the domain spacing, the DMI | Based on …, … is estimated … | 报告间接估计及文献参照。 |
| S5 · p5左 | In particular, when the initial magnetic | When …, … | 先解释强约束情形。 |
| S6 · p5左 | On the contrary, under a moderate | Under …, … | 改用较弱驱动说明手性差异。 |
| S7 · p5左 | In the special case when such | In the special case …, … | 收窄到不对称回线的条件。 |
| S8 · p5左 | Indeed, from the MOKE images shown | From …, while …, … | 同一图里比较中心钉扎和边缘扩展。 |
| S9 · p5左 | Nevertheless, more devices with different sample | More devices … | 以仍缺的样本限制普适性。 |


## R33　TMAG · 2024　负隧穿磁阻

[III. Results and Discussion](<../assets/library.html#open/Interfacial Resonance States-Induced Negative Tunneling Magneto-Resistance in Orthogonally Magnetized CoFeB-MgO-CoFeB.pdf>)

第二节展示膜层与界面。第三节用厚度、偏压、角扫描和计算形成四重对照，贡献在解释反常现象。

### P1 · p2左

把表征过的薄膜转成椭圆器件，给实际尺寸。

无新图，承第二节结构。 〔图表页 p2〕 一句切换样品形态。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Following the growth and structural characterization | Following …, the film was patterned … | 沿用上一节的结构表征，以加工和尺寸接电学。 |

### P2 · p2右→3左

交代两探针测量与方向约定，先给薄势垒常规行为，再给厚势垒高负偏压反常项，定义变化率。

引 Fig. 1c、Fig. 2a–c。 〔图表页 p2、p3〕 先同体系比厚度，再在各自样品内变偏压，避免混用参照。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | Afterward, magneto-transport measurements were conducted using the two-probe | Measurements were conducted … | 点明测量法。 |
| S2 · p2右 | As illustrated in Fig. 1(c), the gate | As illustrated …, … | 给栅压、方向和层的定义。 |
| S3 · p2右 | According to the Julliere equation, the conductance | According to …, … | 把磁化夹角与电导连接。 |
| S4 · p2右 | Experimentally, the zero-field resistance R0 | Experimentally, resistance … | 给零场共同参照。 |
| S5 · p2右 | However, the TMR behavior exhibits a strong | Behavior exhibits … | 从共性转到厚度差异。 |
| S6 · p2右 | In the t = 2.5 nm | In the thinner device, … | 定义常规平行态下的极值。 |
| S7 · p2右 | In the meantime, the voltage-dependent TMR | Meanwhile, … | 补薄器件随偏置的趋势。 |
| S8 · p2右 | On the contrary, the TMR slopes | Slopes … | 用相同指标转向厚器件。 |
| S9 · p2右 | As highlighted in Fig. 2(b), when | When …, resistance … | 把异常限定在高场、大负压，补另一极性弱效应。 |
| S10 · p3左 | In addition, the characteristic field Bmin | The characteristic field … | 再定义描述反常的特征点。 |
| S11 · p3左 | Quantitatively, the change of the two-terminal | Quantitatively, … | 规定变化率分母与参照场。 |
| S12 · p3左 | As displayed in Fig. 2(c), the ΔR | As displayed …, the ratio … | 将变化率落到指定电压与面板。 |

### P3 · p3左→4左

分解正负分量，提取相反的场依赖，用界面差别解释极性，再核对其他解释的材料前提。

引 Fig. 2d 与 2b/c 插图。 〔图表页 p3〕 拟合可解释两种分量，竞争假说还需要独立测量。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Considering the potential influence of IRS | Considering …, … | 为界面态假说选取分量模型。 |
| S2 · p3左 | The fitting result, exemplified in the inset | The fitting result … | 先检查不同斜率能否同时重现。 |
| S3 · p3右 | Strikingly, the extracted pseudo-anisotropy fields Bk’ | Fields … exhibit opposite … | 比较提取量的相反电压趋势，再对照旧图。 |
| S4 · p3右 | In fact, in our as-grown MTJ | In our … structure, … | 用真实结构解释上下界面差别。 |
| S5 · p3右 | Consequently, the strengthened transport of minority | Consequently, … | 把输运通路连到负分量。 |
| S6 · p3右 | On the other hand, the less | The less ideal … | 换界面解释另一极性较弱的信号。 |
| S7 · p4左 | It is worth noting that the negative | The effect … also … | 交代已有竞争解释。 |
| S8 · p4左 | However, in the CoFeB layer, the valley | In …, … can be disregarded | 用材料能带条件检验第一种。 |
| S9 · p4左 | On the other hand, the bulk–interface | Coupling … requires … | 用厚度前提检验第二种。 |

### P4 · p4左→5左

同样两种厚度做角扫描，从二重到四重对称，与负 TMR 的起始电压对齐。

引 Fig. 3a–c、Fig. 2b。 〔图表页 p4、p3〕 3 nm 器件两个信号都在 −600 mV 附近变化，增强共同机制的解释力。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | To further validate the underlying TMR | To further validate …, … | 改用独立的角度测量。 |
| S2 · p4左 | Fig. 3 summarizes the corresponding TAMR | Fig. 3 summarizes … | 两厚度共用一图。 |
| S3 · p4左 | By successively rotating the external magnetic | By rotating …, … | 说明角扫描动作和薄样品结果。 |
| S4 · p4右 | Specifically, the TMR values reach their | Specifically, … | 给极值所在方向。 |
| S5 · p4右 | In contrast, the TAMR polar plots | In contrast, polar plots … | 用同坐标读厚样品的新对称性。 |
| S6 · p4右 | Based on the tight-binding model, once | Based on …, … | 由方向分布进入理论解释。 |
| S7 · p4右 | In this scenario, the enhanced IRS | In this scenario, … | 说明界面态增强时的中间环节。 |
| S8 · p5左 | Accordingly, this modification leads to the appearance | This modification leads to … | 回到厚势垒的图样。 |
| S9 · p5左 | More importantly, it is found that the onset | The onset voltage triggers both … | 同一电压连接两幅图，给共同机制增加证据。 |
| S10 · p5左 | Furthermore, we need to point out | The intrinsic … can be negligible … | 补查磁层自身响应的干扰。 |

### P5 · p5左

把界面假说换成可计算的结构，给能量判据、层数和晶格设置。

引 Fig. 4a。 〔图表页 p4〕 说明计算模型如何对齐实物厚度。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | In order to evaluate the IRS | To evaluate …, … | 为计算设一个实验未直接回答的问题。 |
| S2 · p5左 | In particular, the interfacial formation energy | Formation energy … | 写明结构选择准则与参照。 |
| S3 · p5左 | Fig. 4(a) depicts the most stable | Fig. 4(a) depicts … | 给稳定构型和能量值。 |
| S4 · p5左 | Subsequently, the projected density of states | Subsequently, … | 由结构切到态密度分析。 |
| S5 · p5左 | To match the as-grown MTJ film | To match …, … | 将层数换算成与样品对应的厚度。 |
| S6 · p5左 | In addition, the in-plane lattice constant | In addition, … | 补晶格与计算尺寸条件。 |

### P6 · p5左→5右

由既有理论转到态密度峰，比较随厚度的变化，再解释负 TMR 与四重图样。

引 Fig. 4b、Fig. 2c。 〔图表页 p4、p3〕 以计算趋势解释两个独立观察，不把相关性写成唯一因果。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | Previous studies have suggested that the majority | Previous studies … | 先给界面态的文献预期。 |
| S2 · p5左 | Accordingly, Fig. 4(b) presents the calculated | Accordingly, Fig. 4(b) presents … | 指定计算图及对照结构。 |
| S3 · p5左 | It is seen that two IRS | Two peaks … | 先读峰位，再解释。 |
| S4 · p5左 | In accordance with the physical model | In accordance with …, … | 接回前面提出的模型。 |
| S5 · p5左 | As the overall S2 amplitude | As … increases …, it implies … | 沿厚度、峰强和偏置返回两个实验现象。 |
