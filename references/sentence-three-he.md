# 第三部分逐句对读　Chang He 署名六篇

[第三部分的句法与仿写](section-three.md) · [图文重点](section-three-focus.md) · [期刊段落](section-three-journals.md) · [会议段落](section-three-conferences.md) · [其他通讯样本](sentence-three-kou.md)

按论文、段落和句子在段内的顺序读。第一列定位句子开始的页栏，第二列为句首片段，合并断词、上下标和行间空格。第三列是为教学压缩的英语句法提示，省略细节，有时调整语态。第四列给写作解读与迁移时的提醒。原文时态、从句、数值一律回 PDF 核查。公式引导语连同公式及 where 的说明一起算，分号连接的分句不拆。R10 段首行内短标题与首句合读。R04 的乘点不作句号。

## R12　EDL · 2026　低阈值工艺

[III. Cryo-CMOS Device Characterizations](<../assets/library.html#open/Sub-0.2 V-VTH Cryo-CMOS Technology via Halo Implantation and Metal-Gate Engineering.pdf>)

第二节用工艺方案降低阈值，同时提出零偏漏电的风险。第三节让同一张图依次回答目标、代价、驱动和工作电压。第四节 Fig. 4 才进入文献对标。

### P1 · p2左→3左

先给两种极性、沟道长宽范围及 Y 函数提取理由，再报 10–298 K 内的阈值和零偏电流随温度的变化。

引 Fig. 3a/b。先看阈值绝对值能否保持在 0.3 V 以下，再看降温时的漏电。 〔图表页 p2〕 漏电降六个数量级的终温，正文作 10 K，图注作 77 K。引用降幅前需核原始条件。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | To provide a comprehensive assessment of the 28nm | To assess …, measurements were … | 目的短语承接工艺，主句交代测量，句末铺开两维几何。 |
| S2 · p2左 | Herein, the Y-function method was utilized | Y … was used … to avoid … | 把提取方法和要规避的自热误差写成因果。 |
| S3 · p2左 | As depicted in Fig. 3a, both Cryo-NMOS | As depicted …, both … exhibit … | 先定位 a 图，再用双极性主语报全温区上界，句尾回应低压目标。 |
| S4 · p2右 | In the meantime, Fig. 3b reveals | Fig. 3b reveals …, and … | 换图不换样品，从漏电降幅写到缩放规律，再解释受抑的通路。正文与图注的终温不一致。 |

### P2 · p3左

把提前速度饱和与声子散射减弱放在一句，报告饱和电流净变化。再从 SS 下降推到所需过驱动电压。

引 Fig. 3c/d。c 读驱动，d 读过驱动与开关比，供电结论由正文给出。 〔图表页 p2〕 以 77 K、0.6 V、Ion/Ioff 达 10⁷ 收住。这里的 baseline 是功能门槛。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Furthermore, while the reduced thermal velocity | While …, suppression … improves … | 从句承认不利机制，主句给有利机制，12% 是二者作用下的净变化。 |
| S2 · p3左 | Concurrently, the subthreshold swing (SS) scales | SS scales …, such that … | 报两端值及单位，结果从句把器件斜率译成过驱动需求。 |
| S3 · p3左 | Intriguingly, a supply voltage of 0.6 | A supply of … is sufficient … | 以供电电压作主语，用 sufficient 表达达标，把温度和目标同时落下。勿将纵轴 ΔV 当成 VDD。 |


## R35　MWSCAS · 2026　物理引导解耦网络提参

[III. Deep Learning Methodology for Cryogenic CMOS Compact Modeling](<../assets/library.html#open/Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling.pdf>)

第二节留下跨温区测试库。第三节先说明传统提参做什么，再解释哪些量交给网络、为什么拆分、如何回到器件与电路。Fig. 4 比方案，Figs. 5–8 逐层检查适用范围。

### P1 · p2左→2右

从传统优化的偏置与温度覆盖写起，保留物理约束，改动参数获取方式，预告三步。

无新图。参 Fig. 4 看模型分工。 〔图表页 p3〕 用已有工作定义共同任务，下一段解释进入提参前先处理什么。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Conventional compact model parameter extraction (MPE) | Conventional extraction relies on … | 先承认传统法的物理基础，让新方法有共同任务。 |
| S2 · p2左 | In this study, while adhering to these fundamental | While adhering to …, we propose … | 保留条件置前，作者只在提出新策略时出场。 |
| S3 · p2左 | The complete workflow is systematically divided | The workflow is divided into … | 三项并列预告后文，读者先知道终点是电路。 |

### P2 · p2右 A

默认温度模型在低温会失真，先停用相应方程，清除内建温度系数。

无新图。 交代物理参数的起点，让读者知道后续网络负责哪些变化。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | It is first noted that before | Before extraction, … are … | 把前置操作、失效温区和错误后果写在一起。 |
| S2 · p2右 | Likewise, all built-in temperature coefficients, particularly | Likewise, … are nullified | 平行补完系数处理，点出最相关的三类。 |
| S3 · p2右 | As a result, this initialization helps | As a result, this … helps … | 用 helps 收束目的，避免提前承诺最终误差。 |

### P3 · p2右 A

从 I–V 数据提取转移、输出、体偏与工艺变异四组量，分别说明它们约束的行为。

引 Fig. 3。读每个标注点对应的物理量。 〔图表页 p2〕 按要识别的效应组织输入，第四组为统计验证预留位置。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | After the model initialization process, the framework | After …, the framework proceeds … | 复用上段的初始化名词切到选特征。 |
| S2 · p2右 | To align the DL model’s behavior | To align …, … are extracted | 目标先行，用被动句把仿真和提取串成来源。 |
| S3 · p2右 | As exemplified in Fig. 3, these descriptors | As exemplified …, … are classified … | 先报组数，给 Fig. 3 阅读顺序。 |
| S4 · p2右 | In particular, the first group IN1 | IN1 contains …, which … | 用一个例子说明转移特征负责的工作区。 |
| S5 · p2右 | The second group IN2 consists of output | IN2 consists of … | 平行主语切到输出，保持同一信息顺序。 |
| S6 · p2右 | To account for the back-gate control | To account for …, IN3 incorporates … | 先说明体偏的必要性，再引入不同偏置。 |
| S7 · p2右 | Finally, to quantify process-induced variations, the fourth | Finally, to quantify …, IN4 … | 统计组放最后，提前引入后文要验证的变异。 |
| S8 · p2右 | This structured feature engineering ensures that the neural | This … ensures … | 回指四组共同目的，物理含义在此已清楚，鲁棒性留待验证。 |

### P4 · p2右→3左 B

先报整体网络扩宽、延长训练仍难收敛，再解释冲突，提出按物理关联划分输入和输出，举体偏阈值差。

引 Fig. 4a/b。上下行各放结构与 MAE，两张误差图的横轴分别止于 1000、200 轮。 〔图表页 p3〕 把失败现象放在方法前面。结构、训练预算与损失都可能改变，不能据图折算同预算加速倍数。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | Mapping a large volume of electrical | Mapping … presents … | 以映射任务作主语，明确瓶颈在多目标收敛。 |
| S2 · p2右 | For instance, it is reported that even | Even expanding … fails to … | 即使加宽和加长仍不达标，图号和引文紧跟限制。 |
| S3 · p3左 | This degradation is primarily attributed to severe | This degradation is attributed to … | 用前句现象做主语引出冲突假说，并举不相关参数。 |
| S4 · p3左 | To overcome this limitation, we propose | To overcome …, we propose … | 困难直接引出拆分，图号从 a 切到 b。 |
| S5 · p3左 | In this regard, the target compact | Targets are also clustered … | 用 also 补上标签端，让输入输出对应。 |
| S6 · p3左 | Here, to warrant physical decoupling at the input | To warrant …, groups … undergo … | 限定哪些组需要额外预处理。 |
| S7 · p3左 | For example, instead of adopting the absolute | For example, … is driven by … | 体偏阈值差把抽象的解耦落到输入量。 |
| S8 · p3左 | Correspondingly, output labels with low cross-correlation | Correspondingly, … are isolated … | 回到输出，给出低相关标签的归属。 |
| S9 · p3左 | As a result, such a partition | Such a partition prevents … | 作者给出作用机制，仿写时按梯度证据选用 reduces 或 is intended to reduce。 |

### P5 · p3左→3右 B

从分组推进到组内结构，以最复杂的 256–512–256 为例，再交代加权损失和 MAE。

引 Fig. 4b。正文报 50 轮后 MAE 低于 0.06，图注另述 200 轮内的表现。 〔图表页 p3〕 区分达到阈值、训练终点和运行时间。结构动机与单项消融要分开写。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Beyond the clustering of physical parameters | Beyond …, subnetworks also use … | 从组间分工转向组内结构。 |
| S2 · p3左 | Each architecture is customized to match | Each … is customized to … | 先给选型准则，避免突然列超参数。 |
| S3 · p3左 | In particular, considering the significant physical | Considering …, … uses … | 以最复杂的物理行为解释最大网络。 |
| S4 · p3左 | In this maximal architecture, the expansion | Expansion … facilitates … | 单讲扩维层负责什么。 |
| S5 · p3左 | This high-dimensional projection enables the network | This projection enables … | 回指投影，说明希望分辨的相互作用。 |
| S6 · p3左 | The subsequent reduction in neuron count | The reduction … serves as … | 对称写回缩层，降低过拟合是设计动机。 |
| S7 · p3右 | Furthermore, a weighted Mean-Squared-Error (MSE) loss | A weighted loss is implemented … | 由结构换到优化目标。 |
| S8 · p3右 | Afterwards, by assigning customized penalty weights | By assigning …, … exhibits … | 举温度敏感参数说明权重偏向，留意两项效果都需证据。 |
| S9 · p3右 | Notably, this tailored training methodology also | MAE … decreases below … after … | 给误差阈值和轮次，使收敛主张可查。 |

### P6 · p3右 C

固定 4.2 K，先看代表性 NMOS 多偏置曲线，再给所评估两种极性的平均 RMS 拟合误差。

引 Fig. 5。转移和输出分列，测量与仿真叠绘。 〔图表页 p3〕 代表图说明拟合形态，低于 6% 的总体数字另有样本范围。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | After parameter extraction via the decoupled | After …, accuracy is evaluated … | 从提参过渡到评估，先报温度和两类对象。 |
| S2 · p3右 | Fig. 5 displays both the measured | Fig. 5 displays … | 图作主语，同时交代几何、偏置和曲线来源。 |
| S3 · p3右 | Benefiting from the physics-guided decoupled neural | The model captures … with … | 先写捕获的物理行为，再给跨样本误差口径。 |

### P7 · p3右→4左 C

回扣 IN4，比较局部失配和全局变化。先测量相对室温增加 17% 和 10%，再按同序给仿真 20% 和 9%。

参 Fig. 6。正文未直接点图号，左、右分别示局部与全局，图为 1000 次 Monte Carlo。 〔图表页 p4〕 配对顺序让读者直接读出偏差。单管拟合之外再检验统计行为。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | In addition to the accurate single-device | In addition to …, variations … | 从单管转向分布，点名 IN4 完成回扣。 |
| S2 · p3右 | Quantitatively, experimental measurements of σΔVtlin indicate | Measurements … indicate that … | 明确室温参照，局部与全局按固定次序报数。 |
| S3 · p3右 | In close agreement with these physical | Simulations … yield … | 同序复写，读者可直接相减。 |
| S4 · p4左 | Consequently, these results validate our proposed | These results validate … | 限定为支持模型用途，避免从两项统计量推出良率。 |

### P8 · p4左 D

从离散温度的参数转向连续温标，每参数配轻量网络，按量纲列误差。

引 Fig. 7。阈值及统计量用 mV，饱和电流及归一化变化用百分比。 〔图表页 p4〕 写清覆盖温区与指标。连续拟合本身不能证明留出温度预测。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | To enable the continuous-temperature device model | To enable …, a function is required | 先解释离散点还缺连续温度关系。 |
| S2 · p4左 | Given the inherent capability of neural | Given …, equations are replaced … | 交代替代对象及每个参数的网络规模。 |
| S3 · p4左 | This streamlined network topology adeptly maps | This topology maps … while … | 并列拟合与开销，速度收益需另给计时。 |
| S4 · p4左 | As highlighted in Fig. 7, our | As highlighted …, … is validated … | 由结构回到跨温区测量。 |
| S5 · p4左 | Specifically, the model achieves absolute prediction | Specifically, … within … | 阈值与波动共用绝对误差单位。 |
| S6 · p4左 | Moreover, the relative fitting discrepancies for IDsat | Moreover, … within … | 换为电流类的相对口径，分句避免混淆。 |

### P9 · p4左→4右 E

以 101 级环振承接模型卡，核对流片频率随温度的变化，再给工艺角范围。

引 Fig. 8。实测对仿真与 TT、FF、SS 曲线分开读。 〔图表页 p4〕 频率预测误差在 10% 以内只对应这里验证的电路。仿真工艺角提供设计参考。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | To further verify the practical applicability | To further verify …, an RO is designed | 目的状语说明为何选择电路，主句点明级数。 |
| S2 · p4右 | After chip tape-out, simulations utilizing the neural-extracted | After tape-out, simulations … are compared | 把模型卡与实测的来源放在一句。 |
| S3 · p4右 | As depicted in Fig. 8, the calibrated | The model tracks … with … | 先说跟踪温度趋势，再给频率误差界。 |
| S4 · p4右 | Additionally, the simulated TT, FF, and SS | Additionally, … curves establish … | 工艺角换成仿真主语，区分实测点。 |
| S5 · p4右 | Ultimately, this circuit-level correlation confirms the framework's | This … correlation confirms … | 回到设计可用性，结论限于该电路证据。 |


## R05　TCAS-II · 2026　低温基准源与稳压器

[III. Measurement Results](<../assets/library.html#open/Cryogenic Model-Guided All-CMOS Voltage Reference and LDO for 30-298 K Operation With a 34.5 ppm-K Temperature Coefficient.pdf>)

第二节末尾的可调偏置与补偿支路决定第三节要做哪些开关对照。图序先确认样片，再看校准、误差、稳压、功耗和瞬态。最后一组含后仿。

### P1 · p3右

先写 PDK、工艺和两块电路面积，再给封装与 30–298 K 测量环境。

引 Fig. 4(a–c)。芯片、模块与腔体。 〔图表页 p3〕 实物图交代数据怎么来，为下一段温扫划范围。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | The proposed cryogenic voltage reference and power-supply | The system was designed … and fabricated … | 把设计工具和工艺放在同一被动句。 |
| S2 · p3右 | Figs. 4(a) and (b) show the chip | Micrographs show …, where … | 图先行，从句分别报两个模块的面积。 |
| S3 · p3右 | The chips were wire-bonded to a PCB | Chips were bonded … and characterized … | 由实物转向测试环境，以实际温区收尾。 |

### P2 · p3右→4左

先看目标电压，再比较修调前后的温度系数。对 LDO 重复同样顺序，回到式 (4) 解释，交代 150 K 校准点、分段控制与 77 K 以下下偏。

引 Fig. 5(a/b) 及 Fig. 2(b)、Fig. 3(b)。两路输出分面，再指回实施位置。 〔图表页 p4、p2、p3〕 VR 的 TC 从 109.58 降到 55.58 ppm/K，下降 49.3%。0.5 V 是目标，未修调才是基线。说明校准成本。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | Temperature-dependent measurements were carried out on | Measurements were carried out to … | 宣布两路输出与稳定性问题。 |
| S2 · p3右 | As highlighted in Fig. 5(a), the measured | The measured voltage remains close to … | 先写读图的第一印象，标明目标。 |
| S3 · p3右 | However, it is noted that the untrimmed | However, the untrimmed … drifts … | 把读者注意力从绝对电平移向未调斜率。 |
| S4 · p4左 | In contrast, after enabling the 4-bit | After enabling …, TC drops by … | 回指第二节操作，成对给终值和相对降幅。 |
| S5 · p4左 | Concurrently, the measured LDO output voltage | Concurrently, … is shown at … | 切到 LDO，同时补负载。 |
| S6 · p4左 | The untrimmed output voltage has an average | The untrimmed … has … | 先报均值和 TC，保持前后同口径。 |
| S7 · p4左 | After enabling the resistor-ratio trimming calibrated | After enabling …, … is reduced to … | 同序给修调后两个值，写清校准温度。 |
| S8 · p4左 | This trim is not a global | This trim changes …, thereby … | 回扣公式中的权重，把调斜率的机制说明白。 |
| S9 · p4左 | Here, the 150 K trim point | The point is selected to … | 把 150 K 与既有工作的可比性相连。 |
| S10 · p4左 | During the measurements, a piecewise digital | A piecewise strategy is applied … | 补出分段条件，让平均性能可解释。 |
| S11 · p4左 | Meanwhile, the resistor ratio is selected | The ratio …, whereas the current … | 平行分句把两个调节量放回各自电路图。 |
| S12 · p4左 | Besides, we need to point out | Both … display …, possibly due to … | 主动指出低温端残差，用 possibly 标记机制推测。 |

### P3 · p4左→4右

总体拟合之后缩到一颗代表芯片，按码逐点说明 30 K、77 K 的有符号误差和尾部。

引 Fig. 6。读横轴和每个点代表的样本单位。 〔图表页 p4〕 把总体一致和局部偏差放在一起。码间散布不能当作片间良率。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | Intriguingly, benefitting from the accurate cryogenic | Measured data … are consistent with … | 先给总体吻合度，保留两种电路各自的量。 |
| S2 · p4左 | To further justify the efficacy of the cryogenic | To further justify …, Fig. 6 plots … | 改变观察尺度，缩到同一芯片与两点温度。 |
| S3 · p4左 | Here, each data point reflects the discrepancy | Each point reflects … | 明确一个点对应一个修调码。 |
| S4 · p4左 | At T = 30 K, the measured | At 30 K, the mean … with … | 给有符号均值及两端。 |
| S5 · p4右 | At T = 77 K, the mean | At 77 K, … yet … | 同序报另一工况，强调均值靠近零时尾部仍在。 |
| S6 · p4右 | Therefore, the above analysis validates that our | The analysis validates … guidance | 把结论限定为设计指导。 |

### P4 · p4右

固定 1.6–2.0 V 供电范围，分开解释基准和 LDO 的线性调整率，再回到 II-B 的环路增益。

引 Fig. 7(a)，参同图另一面板。 〔图表页 p4〕 在敏感性增加时仍报告可工作的条件，避免泛称不受温度影响。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | In view of the line-regulation characteristics | Fig. 7(a) reveals that, within … | 先框住供电范围再读温度敏感性。 |
| S2 · p4右 | In contrast, although the Vref LDO | Although …, … is more sensitive … | 让步处理看似相近的斜率，指出差异维度。 |
| S3 · p4右 | This is because although the LDO | This is because … | 回到 II-B 的环路增益变化。 |
| S4 · p4右 | Nevertheless, the stable operation of the LDO | Stable operation is achieved … | 用运行状态收尾，保留工作范围。 |

### P5 · p4右

给 1 mA 负载下全系统功耗，报峰值温度和各支路贡献。

引 Fig. 8(a) 实测。正文述随温度变化，图展示 77 K 的分项。 〔图表页 p5〕 把改善的代价单列，指出主要功耗来自哪里。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | Fig. 8(a) plots the measured power-consumption | Fig. 8(a) plots … at … | 图、被测总量、横轴和固定负载同句。图内是 77 K 单点分解。 |
| S2 · p4右 | The total power reaches its maximum | Power reaches …, where … | 先峰值再拆贡献，支路顺序服务于找主耗能项。 |

### P6 · p4右→5左

明确后仿，先与缺启动比较器的结构对照，再看 77 K 加载和卸载的过冲、欠冲与恢复。

引 Fig. 8(b/c) 后仿，分别对照启动波形、读负载阶跃。 〔图表页 p5〕 将启动对照和单方案瞬态分开。估算的调整率保留 estimated。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | In addition, the dynamic behaviors of the cryogenic | Behaviors are evaluated via … | 首句切换到后仿，防止读者沿用上段实测身份。 |
| S2 · p4右 | Fig. 8(b) compares the simulated startup | Fig. 8(b) compares … with … | 基线用缺少的部件定义。 |
| S3 · p4右 | It is seen that our design | Our design generates … and enables … | 从脉冲变短推到反馈和过冲。 |
| S4 · p5左 | On the contrary, as shown in Fig. 8(b) | The traditional architecture suffers … | 同指标回写对照的过冲和建立时间。 |
| S5 · p5左 | Fig. 8(c) shows the simulated LDO | Fig. 8(c) shows … at … | 换到负载阶跃，重新给温度。 |
| S6 · p5左 | Unlike room-temperature designs retrofitted for cryogenic | The network preserves … without … | 把补偿策略和过慢建立的风险相连。 |
| S7 · p5左 | In particular, when the load current | When … steps …, … recovers … | 一次写完加载和卸载，各自给恢复时间。 |
| S8 · p5左 | As a result, the corresponding load | Regulation is estimated to be … | 保留估算动词与电流跨度。 |


## R09　JEDS · 2025　统计模型与 PDK

[III. Cryogenic Circuit Design Based on Generic Cryo-CMOS Platform](<../assets/library.html#open/Generic Cryogenic CMOS Device Modeling and EDA-Compatible Platform for Reliable Cryogenic IC Design.pdf>)

第二节已用测试电路核对模型。第三节把同一套 PDK 交给两种设计，SRAM 展示优化结果，ADC 追踪原电路为何失效。

### P1 · p8右→9左

从晶体管和互连切到单元尺寸与外围库。依次写读写后仿、优化、流片表现和静态电流预测。

引 Fig. 18a–c。读写后仿、功耗与静态电流验证分面。 〔图表页 p9〕 功耗速度是设计结果，静态电流吻合是模型结果，分别归因。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p8右 | After quantifying the low-temperature electrical properties | After quantifying …, we applied … | 把上一节的器件和互连压成时间从句，主句转向应用。 |
| S2 · p9左 | For instance, considering the driving strengths | Considering …, … is adjusted … | 先交代驱动变化，再说明单元尺寸为何改。 |
| S3 · p9左 | Meanwhile, the peripheral circuitries (e.g., pre-charge | Meanwhile, peripherals … | 把同一策略延伸到外围模块。 |
| S4 · p9左 | Fig. 18a shows the post-layout simulation | Fig. 18a shows … | 明确写出后仿和读写、功耗两个观察量。 |
| S5 · p9左 | From these data, we can subsequently | From these data, we … | 承接波形转入优化动作。 |
| S6 · p9左 | As a result, the final taped-out | The taped-out … exhibits …, and … | 性能与模型吻合分成两个谓语，分别指图。 |

### P2 · p9左

用同一模型进入模拟电路。阈值增加约 0.2 V 导致余量不足，举 10 K、500 mV 共模下的仿真停滞。

引 Fig. 3、Fig. 19a/c。器件量、受影响的支路和失效波形。 〔图表页 p4、p9〕 先给原拓扑的具体失效条件，下一段才有理由改结构。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p9左 | In the meantime, such a Cryo-CMOS | Such a strategy proves … for … | 复用方法名，把对象从数字换为模拟。 |
| S2 · p9左 | Here, since the threshold voltage of transistors | Since … increases …, … leads to … | 器件、支路、电流、延迟依次落地。 |
| S3 · p9左 | In extreme cases, the decreased headroom | In extreme cases, … can … | 用最坏工况将趋势变成有条件的仿真失效。 |

### P3 · p9左→9右

增加放电通路，解释交叉耦合支路何时接管、延迟如何保证稳定，最后回到轨到轨运行。

引 Fig. 19b/c。定位新增路径再回读时域波形。 〔图表页 p9〕 把功能恢复落到 10 K、500 MSa/s。区分旧设计失效仿真与新设计波形。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p9左 | To address such challenge, we have | To address …, we redesigned … | 沿用刚才失效的节点，点明多出的路径。 |
| S2 · p9右 | This new design enables an initial | This design enables … until … | 用 until 说清两支路接力。 |
| S3 · p9右 | Furthermore, a slightly delayed clock can be applied | A delayed clock … so that … | 时序条件和稳定性放在一句。 |
| S4 · p9右 | Consequently, the resulting 5-bit flash Cryo-ADC | The ADC can operate … at … | 回到波形，报告低温工作模式和速率。 |


## R10　ISCAS · 2026　低温 VLSI 流程

[III. Cryogenic Standard Cell Library Design](<../assets/library.html#open/Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing.pdf>)

第二节产出低温器件与互连库。第三节解释这些变化如何改写单元设计，从四条规则到一个 DFF，再到 17 种门。

### P1 · p2右

先给传统库的温区，再列器件选型、栅长、宽比与栅指数量。

无新图。 把下一步拆成可独立核查的设计决策。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | Typical standard cell libraries are designed | Typical libraries are designed for … | 给传统库设计边界。 |
| S2 · p2右 | Alternatively, given by the distinct electrical | Given …, our strategy … | 以低温特性为前提预告四项调整。 |

### P2 · p2右

SVT 阈值接近供电，针对过驱动不足选 ULVT，最后检查漏电。

引 Fig. 4a–d。先阈值与驱动，再查关断代价。 〔图表页 p3〕 选择依据是同温器件之间的余量和代价。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | Adopting ULVT devices: As temperature | As temperature decreases, … leads to … | 小标题直接写动作，首句解释物理起因。 |
| S2 · p2右 | As illustrated in Fig. 4a, the VTH | VTH … can rise to … | 阈值与同一电源并列，余量直接可读。 |
| S3 · p2右 | This increase poses critical challenges for high-performance | This increase poses … | 回指增量，拆成性能与降压两项影响。 |
| S4 · p2右 | Given that VTH is closely associated | Given …, selecting … can … | 把掺杂关联转为器件选择。 |
| S5 · p2右 | As indicated in Figs. 4a,b, ULVT | ULVT transistors maintain … | 分极性报可用过驱动并与其他选型比较。 |
| S6 · p2右 | Moreover, benefiting from the intrinsic low | Benefiting from …, the drawback … | 回头检查传统泄漏代价在指定温区的大小。 |

### P3 · p3左

解释室温最短栅长的漏电限制，转入低温放宽条件，以 35 到 30 nm 说明阈值变化。

引 Fig. 4e。 〔图表页 p3〕 把温区差异改写成可执行的栅长规则。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Reducing Gate Length: At room temperature | At room temperature, … is limited by … | 先摆出室温规则的理由。 |
| S2 · p3左 | In contrast, at cryogenic temperatures, the Cryo-CMOS | At cryogenic temperatures, … alleviate … | 换温度，解释限制如何减弱。 |
| S3 · p3左 | This allows us to strategically reduce | This allows us to … | 把观察译成设计自由度。 |
| S4 · p3左 | As illustrated in Fig. 4e, when | When … is scaled …, … decreases … | 给起值、终值和对应阈值差。 |
| S5 · p3左 | Consequently, this short-gate-length design rule can be applied | The rule can be applied … | 用 can 限定可迁移条件。 |

### P4 · p3左

较宽器件在低温有更多驱动增益。在保持目标驱动的前提下减少并联的栅指数量，说明版图和寄生的预期变化。

引 Fig. 4f。 〔图表页 p3〕 写清保持不变的是驱动要求。寄生收益另需验证。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Adjusting driving fingers: Considering that the drive | Considering …, … provides … | 用宽度依赖的增益引出优化空间。 |
| S2 · p3左 | Accordingly, we propose a strategic adjustment | We propose … | 从物理依据切到版图动作。 |
| S3 · p3左 | Specifically, we moderately increase the transistor | We increase …, which … allows … | 增加宽度与减少栅指数量同句，固定目标驱动。 |
| S4 · p3左 | This approach not only maintains the desired | This … maintains … and can reduce … | 保留既有指标和潜在附加收益的语气区别。 |

### P5 · p3右

两极性电流增强不同，推到宽比由 1.2 调至约 1.3，再说明时序目的。

引 Fig. 5a。 〔图表页 p3〕 从 11.9% 与 4.1% 的不对称推导尺寸选择。原文上下拉器件命名须另核。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | Resizing PMOS/NMOS (β) ratio: As displayed | NMOS and PMOS exhibit … | 把两种极性并排作主语。 |
| S2 · p3右 | This causes a mismatch between the NMOS-based | This causes … | 从器件差异推到失衡，仿写核对上下拉器件。 |
| S3 · p3右 | Quantitatively, the IDSAT increases by 11.9% | Quantitatively, … increases by … | 两项电流增量对应宽比的新旧值。 |
| S4 · p3右 | This re-calibration ensures balanced rise/fall times | This recalibration ensures … | 交代调宽比要改善的时序量。 |

### P6 · p3右

把四项调整并入一个 77 K DFF，报面积、功耗和速度。

引 Fig. 5b。 〔图表页 p3〕 给组合结果，避免将三项收益全归给单项调整。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | By taking the aforementioned optimization strategies | Fig. 5b exemplifies … | 从四条规则缩到一个落地单元。 |
| S2 · p3右 | While adhering to standard cell layout | While adhering to …, the design … | 保留版图约束再列实际设置。 |
| S3 · p3右 | These synergistic optimizations collectively enable the optimized | These optimizations … enable … | 复数主语承接组合设计，分别量化三项结果。 |

### P7 · p3右→4左

扩大到 17 种门，先报平均 EDP 再举高收益门。

引 Fig. 6。比较 77 K 优化 ULVT 与 298 K LVT。 〔图表页 p3〕 平均降低 27% 包含温度和选型差异。三项 34% 个例应与均值和其余门的分布同读。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | To evaluate the broader impact of our | To evaluate …, we optimized … | 从个例推到样本集合，给门数及代表。 |
| S2 · p4左 | As summarized in Fig. 6, the fully | Cells at … achieve … compared to … | 平均量紧邻新旧温度和器件类型。 |
| S3 · p4左 | Notably, certain compact cells such as BUFX1 | Certain cells … exhibit … | 均值之后列 BUFX1、NAND3X1、OAI22X1 三个超过 30% 的个体，再给结构解释。 |
| S4 · p4左 | This consistent enhancement across a range | This … across … ensures … | 由跨门一致性连接 VLSI，系统增益仍需下一层数据。 |


## R24　JQE · 2026　跨温区光电二极管

[III. Room Temperature Radio Frequency Performance](<../assets/library.html#open/Cryogenic to Room-Temperature Characterization of Modified Uni-Traveling-Carrier Photodiodes.pdf>)

第二节的直径、异质结与热路径决定可测范围。第三节先把室温参照定义好，第四节才比较低温。

### P1 · p2右

给暗电流、响应度和测试方式。

无新图。 先交代偏压、波长和调制条件。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | The device showed typical dark currents | The device showed … at … | 把暗电流与响应度各自的条件紧贴数值。 |
| S2 · p2右 | The radio frequency characterization of the device | Characterization is implemented by … | 给射频测试方法和调制深度。 |

### P2 · p2右

解释为何选饱和前的光电流，定义理想功率、归一化和饱和判据。

引 Fig. 2。先找最低光电流的归一化零点，再找相对峰值下降 1 dB 处。 〔图表页 p2〕 把比较零点和判定门槛分开。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | The photocurrent levels used for testing | Levels … are selected to … | 先说明要避开的非线性区再指图。 |
| S2 · p2右 | Compression is quantitatively defined as the relative | Compression is defined as … | 同时定义实测量、理想参照和负载。 |
| S3 · p2右 | To facilitate comparison, the compression value | To facilitate …, … is normalized … | 把最低光电流设为公共起点。 |
| S4 · p2右 | The saturation current, together with its corresponding | Current … is identified … where … | 用条件从句给出相对峰值下降 1 dB 的读法。 |

### P3 · p2右→3左

中等电流增强输运，继续增大可能引入空间电荷限制。

承 Fig. 2。 〔图表页 p2〕 给出两种机制的竞争，解释选点为何影响比较。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | At moderate photocurrent levels, photogenerated carriers | At moderate …, carriers modify … | 先锁定电流区间。 |
| S2 · p2右 | The resulting self-induced electric field in the drift | The resulting field enhances … | 用 resulting 回指电场，接输运收益。 |
| S3 · p3左 | However, as the photocurrent further increases | As … increases, accumulation … | 提高电流，切换到限制机制。 |
| S4 · p3左 | Therefore, the RF output and bandwidth | Evolution … reflects competition … | 把两条因果线合成可检验的趋势。 |

### P4 · p3左

由直径引出电流密度差异，按电场增强和空间电荷的权衡选工作点。

引 Fig. 3。 〔图表页 p3〕 交代各尺寸测试点的选择依据。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | For devices with different diameters, the resulting | For different …, variation … leads to … | 由几何转为电流密度。 |
| S2 · p3左 | This variation ultimately governs the transition | This variation governs … | 把密度变化推进到转折位置。 |
| S3 · p3左 | The photocurrent levels in Fig. 3 | Levels … were therefore selected … | 回到图中选点，解释平衡两个效应。 |

### P5 · p3左

高电流下功率增长变慢，解释热效应，按直径归纳带宽、饱和电流和功率。

引 Table I。 〔图表页 p3〕 让后文有三个可按相同尺寸回查的室温基准。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | At high photocurrent levels, the RF | At high …, output … increases sublinearly | 先给可见的次线性，再提出热解释。 |
| S2 · p3左 | This thermal buildup degrades photodetector performance | This buildup degrades … by … | 回指发热，点明受损的输运量。 |
| S3 · p3左 | Table I summarizes the 3-dB bandwidth | Table I summarizes … | 将不同直径的三项量并排，给后文基准。 |

### P6 · p3左→3右

固定 −5 V，扫到 70 mA，报告各直径的共同趋势并解释尚未出现滚降。

引 Fig. 4。 〔图表页 p3〕 用实际扫描上限限定单调区间，保留继续升高电流时的竞争机制。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | The 3-dB bandwidth of devices with different | Bandwidth was measured … under … | 扫参范围和固定偏压放在同一句。 |
| S2 · p3左 | For all device diameters, the bandwidth | For all …, … increases … | 在给定区间内提炼跨尺寸共性。 |
| S3 · p3右 | This behavior is attributed to the self-induced | This behavior is attributed to … | 把趋势接回前述自感电场。 |
| S4 · p3右 | Since the photocurrent range investigated here | Since …, no roll-off … | 明确未达到退化区，解释为何没有拐点。 |
| S5 · p3右 | The consistent trend across all device | The trend … confirms … | 保留室温和适中光电流两个限制。 |
