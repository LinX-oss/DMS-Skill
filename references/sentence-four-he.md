# 第四部分逐句对读　Chang He 署名六篇

[第四部分的句法与仿写](section-four.md) · [图文重点](section-four-focus.md) · [期刊段落](section-four-journals.md) · [会议段落](section-four-conferences.md) · [其他通讯样本](sentence-four-kou.md)

按论文、段落和句子在段内的顺序读。第一列定位句子开始的页栏，第二列为句首片段，合并断词、上下标和行间空格。第三列是为教学压缩的英语句法提示，省略细节，有时调整语态。第四列给写作解读与迁移时的提醒。原文时态、从句、数值一律回 PDF 核查。公式引导语连同公式及 where 的说明一起算，分号连接的分句不拆。有编号的假设或条目按原顺序保留。

## R12　EDL · 2026　低阈值工艺

[IV. Comparisons of Different Technologies](<../assets/library.html#open/Sub-0.2 V-VTH Cryo-CMOS Technology via Halo Implantation and Metal-Gate Engineering.pdf>)

第三节末句把器件指标换成在 77 K 达到指定开关比所需的供电。第四节不重复证明能达标，改问同温文献中处于什么位置、同线器件有何差别、这些差别怎样转成同频功耗。三段依次缩小可比条件，再扩大验证层级。

### P1 · p3左

先圈定已发表低温器件，再分清两个结论。阈值在所列多个节点中比较，饱和电流增幅只对所引 28 nm 工作。

引 Fig. 4。a 读阈值绝对值，b 读单位宽度饱和电流。上下排分 NMOS、PMOS，温度锁在 77 K。 〔图表页 p3〕 85% 与 91% 分别对应 N、P 管相对于 [15] 的变化。不能把最小阈值的比较范围移给电流增幅。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Fig. 4 benchmarks the device performance | Fig. 4 benchmarks … | 先用图作主语，说明数据来源是文献和横比对象，给下一句划范围。 |
| S2 · p3左 | It is clearly seen that our | Devices achieve …, and currents … compared to … | 并列两个结论，前半按 77 K 下所列节点谈阈值，后半用 [15] 作电流基线。两个百分数由极性配对。 |

### P2 · p3左→3右

把对照收窄到同一条 28 nm HKMG 工艺线的 Cryo、uLVT、RVT。比较阈值后固定过驱动读电流，随后恢复真实供电约束，看低压下还能驱动多少。

引 Fig. 5a–d 实测。a 看沟道长度，b 控制过驱动，c 看两种极性的可用范围，d 在两档供电下看温度扫描。 〔图表页 p3〕 等过驱动减少阈值差对比较的干扰。等供电回答实际使用问题。末句保留对照在 0.6 V、77 K 时的驱动上限。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | To further validate the advantages of our | To further validate …, three types … are compared | 先说明为何再做一次比较，用 same 和工艺名称收紧对照。 |
| S2 · p3左 | As illustrated in Fig. 5a, the Cryo-NMOS | As illustrated …, devices … exhibit … | 按长度展开，把几何范围、阈值差和两种选项放在一起读。 |
| S3 · p3右 | Likewise, the saturation current enhancements under | Under the same …, enhancements … are found … | 把等过驱动提前，用插语说明控制了哪种影响。18% 与 36% 在此按 uLVT、RVT 排列。 |
| S4 · p3右 | Benefiting from these salient features, our | Benefiting from …, … and … | 从可用过驱动范围转向指定偏置下的电流。两种极性、两个参照形成四个数，仿写用表或分句。 |
| S5 · p3右 | Correspondingly, the saturated IDSAT value of the optimized | The current reaches … and stays above … even when … | 把高、低供电写在一个句子里，低压残余驱动是重点。 |
| S6 · p3右 | In contrast, neither uLVT nor RVT-NMOS | Neither reference can … under … | 在相同低压条件下报两种对照的上界，给电路验证留出问题。 |

### P3 · p3右

先声明 215 级环振仿真。固定供电看能否振荡和速度，再固定 610 MHz 比较功耗，最后合并动态与静态分量。

引 Fig. 6a/b。a 标低压失效区，b 在同频下分开标出室温 uLVT、77 K uLVT 和 77 K Cryo 的总功耗与分量。 〔图表页 p3〕 同为 77 K、610 MHz，uLVT 需 0.9 V，Cryo 用 0.6 V。4.59 到 2.94 mW 按图约降 36%，正文写 37%。保留差异，同频比较允许电压不同。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | Finally, to evaluate the speed/power benchmarks | Finally, to evaluate …, we simulated … | 由器件跨到电路，首句明示为仿真、环振级数和检查的两项指标。 |
| S2 · p3右 | Benefiting from low-VTH and high-IDSAT traits | The oscillator exhibits … headroom … | 把阈值与驱动两项器件证据压成降压的设计理由。 |
| S3 · p3右 | As displayed in Fig. 6a, the uLVT-based | One RO fails …, whereas … operates … | 同压先比较能否工作，再说明基线达到 610 MHz 所需的更高电压。失效点不计算速度比。 |
| S4 · p3右 | When powered by VDD = 0.9 | When powered by …, frequency … | 另列 0.9 V 的速度结果。写自己的稿时点清 60% 的参照，避免混入降压对照。 |
| S5 · p3右 | In view of power consumption, Fig. 6b | As the baseline is cooled …, power drops from … to … | 先沿 uLVT 自身做温度比较，给两端总功耗与主导分量。 |
| S6 · p3右 | In contrast, when operating at the same | At the same frequency, … lowers dynamic power to … | 切到等频工况，重报电压，2.23 mW 只指动态分量。 |
| S7 · p3右 | On this basis, despite incurring 0.71 | Despite …, total power … compared to … | 把 0.71 mW 静态代价加回来。总量对总量，正文 37% 与图示约 36% 分开记录。 |


## R35　MWSCAS · 2026　物理引导解耦网络提参

[IV. Conclusion](<../assets/library.html#open/Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling.pdf>)

第三节 P9 的 101 级环振把模型带回电路。第四节一段五句，以 Table I 归纳方法覆盖，用环振回答能否用于设计，最后限定未来迁移。图表位置靠近第三节，首次正文引表却在第四节。

### P1 · p4右

先命名物理引导的解耦方法。按任务、温度、自动化和电路验证比较两项工作，接着说明温度关系的实现，最后回到流片再提出 FinFET 方向。

引 Table I，承 Fig. 8，参 Fig. 4 和 Fig. 7。表中两项对照各缺不同能力，表内没有统一测试集上的时间和误差列。 〔图表页 p4、p3〕 另一种 FCN 同样标为高自动化。优势落在多温区、标称与统计并行覆盖、流片验证的组合。BSIM-CMG 是迁移设想。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | This article proposes a physics-guided, decoupled | This article proposes … for … | 一句恢复方法的限定词、任务与环境，承接上一段电路验证后回到全篇。 |
| S2 · p4右 | As benchmarked in Table I, the methodology | As benchmarked in Table I, … addresses … by … | 用表把痛点逐项落到自动化、温区和统计覆盖。不同对照各缺一项，不能说两者都缺所有能力。 |
| S3 · p4右 | By substituting traditional scaling equations with lightweight | By substituting …, the framework … while … | 把替换动作放句首，主句同时谈计算负担和温度依赖。表中没有耗时，迁移时只在有计时时写加速。 |
| S4 · p4右 | The practical applicability of this approach | Applicability is validated through …, demonstrating … | 用流片作验证手段，说明可观察量落在模拟工艺角范围内，限定到 101 级环振。 |
| S5 · p4右 | This work bridges cryogenic device physics | This work …, while providing a possible pathway … | 前半总结已完成的衔接，possible 将 FinFET 标为未来方向。 |


## R05　TCAS-II · 2026　低温基准源与稳压器

[IV. Conclusion](<../assets/library.html#open/Cryogenic Model-Guided All-CMOS Voltage Reference and LDO for 30-298 K Operation With a 34.5 ppm-K Temperature Coefficient.pdf>)

第三节结束于 77 K 负载阶跃后仿。第四节转回全篇，按电压基准和 LDO 两个模块的固定顺序压缩结果，同时给占地和负载范围。

### P1 · p5左→5右

一句说明 PDK 指导的电路。第二句将两项温度系数与各自的修调后电压配对，第三句从面积和负载调整率回到供电用途。

引 Table I，参 Fig. 5a/b 的实测修调前后与 Fig. 8c 的后仿。表中负载调整率右上角 b 标注仿真。 〔图表页 p5、p4〕 55.58、34.51 ppm/K 对应不同模块。横比需看温区、样本、修调和 N.A.，避免把 0.4 mV/mA 概括成实测，或把两个模块互当对手。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | In conclusion, this brief demonstrates cryogenic-PDKguided | This brief demonstrates … guided by … | 先给设计依据与两类电路，把上一节的后仿结果收回全篇范围。 |
| S2 · p5左 | As summarized in Table I, our | As summarized …, the design achieves … while delivering … | 先限定比较类别，用 respectively 保持两路 TC 与修调电压的同序关系。最高级先查表内可比项。 |
| S3 · p5右 | With compact footprints | With … footprints and … regulation, this work offers … | 把尺寸及负载范围作为用途依据，仿写时补上 77 K 和后仿标记，避免实测与仿真混读。 |


## R09　JEDS · 2025　统计模型与 PDK

[IV. Conclusion](<../assets/library.html#open/Generic Cryogenic CMOS Device Modeling and EDA-Compatible Platform for Reliable Cryogenic IC Design.pdf>)

第三节用 SRAM 和 ADC 展示模型参与设计的方式，最后一段解决低温放电不足。结论把具体节点抽回到从器件到电路的整套平台。

### P1 · p9右

列平台三项工作，合并直流、射频及变异与失配的依据，再用 10 K 下的模拟和数字电路说明用途。

无新图。承 Fig. 18a–c、Fig. 19a–c。前者读阵列及静态电流核对，后者读原结构停滞、改后通路和响应。 〔图表页 p9〕 模型与测量相符、用模型找到失效原因、改电路恢复功能是三类结果。结论选择覆盖范围，不给无统一基线的平台提升率。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p9右 | In conclusion, this work elaborates a generic | The platform encompasses … | 三个并列名词还原表征、模型、EDA 仿真的次序，概括不同电路的共同基础。 |
| S2 · p9右 | Both the temperature-dependent DC and RF | Both … measurements and … analysis … | 由直流射频数据和统计分析共同作主语，给上一句的平台可信度提供两类证据。 |
| S3 · p9右 | By extending the PDK library to the T | By extending …, we demonstrate …, thus … | 用低温边界带出从器件到电路的用途，把具体案例归纳到模拟与数字两个范围。 |


## R10　ISCAS · 2026　低温 VLSI 流程

[IV. Cryogenic RISC-V Processor Performance](<../assets/library.html#open/Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing.pdf>)

第三节 P7 统计 17 种标准单元的 EDP。第四节把单元库、前端器件和后端互连一并带进同一处理器。证据来自 EDA 实现及分析，版图不能替代芯片测量。

### P1 · p4左

给出整合的低温设计流程，选择 32 位处理器，展示实现和核心尺寸，将缓冲器数量与驱动能力联系起来。

引 Fig. 7。全版图和核心平面图并列，区分含焊盘环的整体与 220 × 270 μm 核心。 〔图表页 p4〕 图证明应用对象及位置。缓冲器减少的具体贡献还需实例数量或受控设计对照。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | Leveraging the proposed Cryo-VLSI design flow | Leveraging …, we integrated … | 保留第三节的单元库，再列前端和后端，提示后文是联合实现。 |
| S2 · p4左 | This integrated flow was subsequently applied | This integrated flow was applied to … | 复用上句产物，给出验证载体及选择理由。 |
| S3 · p4左 | As a result, the final design | The final design … is shown … | 图号放句尾，明确可见的是带焊盘环的版图。 |
| S4 · p4左 | Benefiting from the enhanced current drive | The number … was reduced, resulting in … | 以缓冲器数作中间量，结果接核心尺寸。单图不足以量化每一环的贡献。 |

### P2 · p4左

先用时序分析读出两套配置的最高频率，再固定 0.9 V 和共同的两个时钟点读总功耗。

引 Fig. 8。先横向看频率上限，再纵向比较 250、500 MHz 的功率。 〔图表页 p4〕 77 K 与 298 K 的峰值约为 666.7 与 500 MHz。正文报同频功耗分别下降 10.8%、7.1%。末尾解释残缺，保留可核的比较。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | After chip design, the power-frequency characteristics | After …, characteristics are evaluated … | 建立两个温度与同一处理器的比较关系，先指 Fig. 8。 |
| S2 · p4左 | According to the timing analysis considering | According to …, the implementation achieves … over … | 先交代关键路径及时序依据，再给上限、基线和相对值。正文、图注和表格有不同精度。 |
| S3 · p4左 | Such an over-clocking performance gain is mainly | Such a gain is attributed to … | 用回指词接住最高频率，归因同时保留单元库与互连。 |
| S4 · p4左 | Concurrently, when both chips operate at the same | When both … at the same …, power is reduced … | 把同频同压写在主句前，250、500 MHz 与两个百分数同序。原文末尾 thanks to higher 后缺对象，仿写到证据为止。 |

### P3 · p4左

分列新旧实现、各自工作点和指标，接着解释漏电、面积与功耗频率比。

引 Table I。77 K 有三行，298 K 有两行。综合读表时先匹配频率，再读第三个工作点。 〔图表页 p4〕 667 MHz 没有室温对应行。温度、器件与流程一起变，收益归于整套配置。归一化面积列需复核分母，功耗频率比以表中约 28.7 μW/MHz 表达更清楚。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | Table I summarizes the comprehensive performance | Table I summarizes … against … | 用表从曲线读数切换到多指标核对。 |
| S2 · p4左 | The evaluation covers multiple operating points | Evaluation covers … alongside … | 分别列出三行和两行，说明哪些点有对应基线。 |
| S3 · p4左 | The comparison encompasses key parameters such | Comparison encompasses … | 预报后续的功率、频率、漏电、面积和派生比值。 |
| S4 · p4左 | Notably, the static power at 77 | Static power … decreases … | 从总功耗抽出静态项，数量级只用于该项，不能移给整机。 |
| S5 · p4左 | Meanwhile, the designed cryogenic RISC-V chips | Implementation … achieves … respectively | 按两个公共频率报告面积变化。先还原归一化基准，仿写用正降幅或带符号变化量。 |
| S6 · p4左 | Furthermore, the cryogenic implementation consistently demonstrates | Power-to-frequency ratio … across … | 用每个工作点共用的派生量收束，保留 μW/MHz 并统一舍入。 |


## R24　JQE · 2026　跨温区光电二极管

[IV. Cryogenic Performance Characterization](<../assets/library.html#open/Cryogenic to Room-Temperature Characterization of Modified Uni-Traveling-Carrier Photodiodes.pdf>)

第三节先定义室温压缩、饱和和带宽。第四节复用尺寸与指标，把比较变量换成温度，先看直流代价和测量下限，再看低光电流下带宽是否可用。第五节才细分输运机制。

### P1 · p3右

由应用的热负载与带宽要求转到三个实测量，明确测量覆盖 5–300 K。

无新图。参第三节的室温 Fig. 4 与 Table I。 〔图表页 p3〕 应用中提及的更低温级是需求背景。测量最低温度另写清楚，各指标也有各自可分辨区间。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | In superconducting quantum computing systems, the heat | In … systems, heat load is constrained … | 承接室温特性，把不同温级的热与带宽需求列为评价背景。 |
| S2 · p3右 | The photodetector presented in this work | The photodetector … demonstrates … | 作者先亮出用途主张，仿写时随实测温区限定。 |
| S3 · p3右 | The cryogenic performance of the MUTC-PD | Performance was characterized to assess … | 由系统需求切回本次验证任务。 |
| S4 · p3右 | Key parameters, including dark current, responsivity | Parameters … were measured over … | 列三个测量量和 5–300 K 扫描范围，后文逐项核验。 |

### P2 · p3右→4左 A

固定 28 μm 器件，先在 −5 V 对比各温度暗电流和密度，主动报告 190 K 以下的噪声限制，再于 −1 V 提取激活能并讨论漏电来源。

引 Fig. 5。主图扫偏压，插图按另一偏压作 Arrhenius 拟合，配式 (1)。 〔图表页 p4〕 低于测量能力时只给上限或说明受限，不能写零。拟合结论与原始读数分清条件。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | he dark current of a 28 μm diameter device | Dark current was measured by sweeping … | 用尺寸、扫描方向和温度定位 Fig. 5。原件该句开头漏印 T，定位保留 he。 |
| S2 · p3右 | Under a −5 V bias, the device | Under …, the device exhibits … | 给 −5 V、300 K 的起点，电流和面积归一量并列。 |
| S3 · p3右 | As the temperature decreases, these values | As temperature decreases, … reach … | 保持前句两个量的顺序，依次给 200 K、190 K。 |
| S4 · p3右 | Below 190 K, dark current measurements | Below …, measurements were limited by … | 以仪器和探针噪声划边界，停止定量外推。 |
| S5 · p3右 | The activation energy is given in Eq. (1) | Activation energy is given … | 从读数转入式 (1)，应明确给的是电流与激活能的关系。 |
| S6 · p4左 | The activation energy was extracted from the temperature-dependent | Energy was extracted … by fitting … | 新报 −1 V 与两条回归坐标，不能沿用主图的 −5 V。 |
| S7 · p4左 | The activation energy Ea of the 28 | The estimate … is …, indicating … | 能量值与带隙比例支持机制解释，次要来源也保留。 |

### P3 · p4左→4右 A

在固定偏压和入射功率下报告响应度，解释降温后的减小，给 5 K 端点和室温参照，再引出吸收关系。

引 Fig. 6，式 (2)。 〔图表页 p4〕 承认响应度的损失，给出 1550 nm 下仍能达到的数值。不要用暗电流的下降方向替代全部指标。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | The responsivity of the 28 μ | Responsivity was measured … under … | 沿用同一直径，切换响应度并重新标偏压。 |
| S2 · p4左 | The incident optical power in the experiment | Incident power was set to … | 单独给入射功率，防止把光学输入量与电偏置混淆。 |
| S3 · p4左 | The reduced responsivity at lower temperatures | The reduced … is attributed to … | 先承认下降，再沿带隙和吸收系数解释。 |
| S4 · p4左 | At 5 K, the device exhibits | At 5 K, … corresponding to … | 温度、波长与响应度同句，再换成量子效率。 |
| S5 · p4左 | At room temperature, the responsivity exceeds | At room temperature, … exceeds … | 短句补室温参照。读者能判断低温保留多少。 |
| S6 · p4左 | The absorption coefficient α is calculated | The coefficient … resulting in … | 引出简化能带关系及近似条件，为器件特例作准备。 |

### P4 · p4右 A

将简化吸收关系落实到实际掺杂层与高场，说明额外吸收来源。

承 Fig. 6 与式 (2)，参 Fig. 1 的层结构。 〔图表页 p4、p2〕 给出机制解释，未对各机制独立量化。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | In the case of the MUTC | In the device studied here, … leads to … | 从一般公式收缩到实物层厚和掺杂，补进材料效应。 |
| S2 · p4右 | Under a reverse bias of −5 | Under a reverse bias …, … further induces … | 把场致吸收列为另一项有偏压前提的解释。 |

### P5 · p4右 B

沿光路与电路交代频响测试。固定 −5 V 比两温度的带宽随光电流变化，再固定 1 mA 扫温与偏压，末两句解释该工作点的应用意义。

引 Fig. 7、Fig. 8。前图横轴为光电流，后图为温度，偏压作分组。第二张图排在第五页。 〔图表页 p4、p5〕 突出在所需低光电流下仍有可用带宽。曲线相近和低温全面超过室温是不同判断。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | Down to cryogenic temperature, the frequency | The response was characterized using … | 切到频率域，交代工具。 |
| S2 · p4右 | A 1550 nm intensity-modulated optical signal | A signal was generated, focused and coupled … | 按激励路径排列三个被动动词。 |
| S3 · p4右 | The photoresponse was collected using a ground-signal-ground | Response was collected … and fed back … | 沿返回路径写到与原信号比较，说明传递关系的参照。 |
| S4 · p4右 | The DUT was biased using a source | The DUT was biased … through … | 补直流端口，闭合测试链。 |
| S5 · p4右 | The bandwidth-photocurrent performance of the 28 | Performance … at both … | 复用相同直径、两个端温，读 Fig. 7 的带宽随光电流变化。 |
| S6 · p4右 | Temperature dependence of the 3-dB bandwidth | Temperature dependence … at … | 换横轴为温度，明确 1 mA 与多偏压，转到 Fig. 8。 |
| S7 · p4右 | This, combined with the high responsivity | This, combined with …, demonstrates … | 把带宽与响应度合读，保持稳定性结论的指标范围。 |
| S8 · p4右 | In practical cryogenic microwave photonic links | The required level is typically … | 引用外部链路要求，交代应用判据。 |
| S9 · p4右 | Considering the device responsivity, a photocurrent | Considering …, … is sufficient … | 由应用反推工作点的合理性，低电流选择与开篇热预算相接。 |
