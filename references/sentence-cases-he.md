# 引言后首节逐句对读　Chang He 署名六篇

[句法与仿写](sentence-style.md) · [图文重点](section-two-focus.md) · [期刊段落](section-two-journals.md) · [会议段落](section-two-conferences.md) · [其他通讯样本](sentence-cases-kou.md)

按论文、段落和句子在段内的顺序读。第一列定位句子开始的页栏，第二列为句首片段，合并断词、上下标和行间空格。第三列用英文压缩重述句子骨架，便于看出主语和动词，有时改用主动语态。原文时态、从句、数值一律回 PDF 核查。公式引导语连同公式及 where 的说明一起算，分号连接的分句不拆。R10 P4 首句按印刷标点合读，宜将金属电阻一句另起。

## R12　EDL · 2026　低阈值工艺

[II. Design of Low-VTH Cryo-CMOS Technology](<../assets/library.html#open/Sub-0.2 V-VTH Cryo-CMOS Technology via Halo Implantation and Metal-Gate Engineering.pdf>)

### P1 · p1右→2左

从式 (1) 分出平带电压和表面势两项。前者对应 TiN 厚度，后者对应 halo 剂量。接着解释沟道几何为何调制灵敏度，最后落到统计波动。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p1右 | In general, the threshold voltage | VTH is given by | 一般关系起笔。式 (1) 后的 where 紧贴参数，把下文能动的量圈出来。 |
| S2 · p1右 | Here, VFB is governed by the gate | VFB is governed by | 让上句的第一个变量作主语，关系从物理量延伸到金属栅厚度。 |
| S3 · p1右 | As shown in Fig. 1a | a weaker dipole lowers VFB | 图号和减薄条件前置，句尾按两种极性报平带电压变化，紧跟文献。 |
| S4 · p1右 | In addition to modifying the RMG | we also optimize VTH | 先回收已讲的栅工艺，再用 we 指明作者加入的第二种手段。 |
| S5 · p1右 | By creating a localized dopant | the implant tunes the potential | 方式短语交代局部掺杂如何起作用，温区和依据收在句尾。 |
| S6 · p1右 | As a result, reducing the halo | a lower dose reduces the barrier | 先给机制预期，再用 Fig. 1b 模拟连起剂量幅度、阈值差和 77 K 目标。 |
| S7 · p1右 | Besides, it is also noted | the effect depends on geometry | 从总体效果转到最敏感的宽短器件，Fig. 1c 放在判断旁。 |
| S8 · p2左 | This is because additional ion-implanted | the profiles explain the difference | This 回指刚才的几何差别，用宽度和长度两条原因解释，不另起现象。 |
| S9 · p2左 | Moreover, such a low halo | a lower dose reduces the peak field | 沿同一剂量变量引入第二项潜在收益，分词短语接到波动敏感性。 |
| S10 · p2左 | Quantitatively, the simulated TCAD data | the simulations show a narrower spread | Quantitatively 后立即给模拟出处、标准差起终值、温度及降幅。末尾聚焦离散。 |

### P2 · p2左

主动提出低剂量可能增加零偏漏电，说明低温为何能缓解，按相同几何比较室温 uLVT 与低温目标，再给制成器件的指标。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Notably, it is known that lowering | lowering the dose raises leakage | 同一动作换作主语，先把最强反问说出，再给温度缓解的物理关系。 |
| S2 · p2左 | Figs. 2a-2c show that by tuning | Figs. 2a–c show the trade-off | 把多个面板作主语，一句交代同几何参照、阈值目标及另外两项代价。 |
| S3 · p2左 | Consistent with our TCAD simulation | the fabricated device exhibits | 先承接模拟，主语换成制成器件。77 K 和实测指标成组出现，图号收尾。 |


## R35　MWSCAS · 2026　物理引导解耦网络提参

[II. Testkey for Cryo-CMOS Characterizations](<../assets/library.html#open/Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling.pdf>)

### P1 · p1右→2左

由规模要求引出 180 nm 测试芯片。沿 FPGA、片上译码、传输门、共享总线解释寻址。再缩至失配对，栅、源、体共用地址，漏端分选，顺序读电流。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p1右 | To facilitate large-scale device characterizations | a test chip was designed | To 开头给规模需求，被动句把新测试载体放到前台，工艺和 Fig. 2 随后落位。 |
| S2 · p1右 | A primary architectural advantage of this test-structure | an advantage is the integration | 直接命名优势，立即点出寻址核心和遍历能力，避免只说先进。 |
| S3 · p1右 | Specifically, the digital addressing vectors | the decoder processes the vectors | 从核心缩到信号，按产生、译码和选通的动作顺序走图。 |
| S4 · p2左 | This hierarchical selection mechanism establishes | selection establishes a path | This 加技术名承接前句动作，末尾说明共享总线一次连谁。 |
| S5 · p2左 | Leveraging this scalable framework, the high-density | the matrix incorporates pairs | 由可扩展的寻址转为样本覆盖，把几何和极性写成设计后果。 |
| S6 · p2左 | Furthermore, the shared-selection strategy is explicitly | shared selection improves fidelity | 复用同一结构，单列第二个目的。下一句须说明失配测量为何受益。 |
| S7 · p2左 | By allocating identical address codes | the architecture shares terminal biases | By 引出共用地址的具体做法，正文解释希望保持一致的条件。 |
| S8 · p2左 | This scheme is complemented by a discrete | a separate bit selects the drains | 接上句未解释的漏端，补出顺序采样所需的例外。 |
| S9 · p2左 | Such a configuration effectively suppresses | the layout suppresses offsets | Such 加结构名总结前两句，把可能的系统偏差定位到布线与寄生。 |
| S10 · p2左 | Consequently, the captured variations are exclusively | the authors attribute the variation | 由误差抑制走到归因。原句的排他性很强，新稿有残余路径时写 reduces 即可。 |

### P2 · p2左

从片内连接切到实物，写芯片在低温腔、仪器在室温，自动取得转移和输出特性，末句把数据库交给建模。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Experimentally, the fabricated chip is placed | the chip is placed and interfaced | Experimentally 提醒读者从设计转到实物。并列动词只交代低温端与室温端怎样连。 |
| S2 · p2左 | This system enables the autonomous | the system enables acquisition | This system 收拢前句连接，具体写出两类曲线，末尾交给下一节建模。 |


## R05　TCAS-II · 2026　低温基准源与稳压器

[II. Circuit Design](<../assets/library.html#open/Cryogenic Model-Guided All-CMOS Voltage Reference and LDO for 30-298 K Operation With a 34.5 ppm-K Temperature Coefficient.pdf>)

### P1 · p1右→2左 A

回扣引言给出的阈值漂移和电压余量，解释为何选 P 型动态阈值 MOS 作为核心器件。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p1右 | Considering that the threshold voltage | a new reference is designed | Considering that 回收引言中的器件约束，用一句交代为什么要重做电路。 |
| S2 · p2左 | In particular, the proposed architecture | the architecture adopts P-type DTMOS | 先点被选器件，再用 since 解释传统结构的电压余量问题。 |

### P2 · p2左 A

给出漏栅相连、亚阈值的工作假设，由漏电流式反解栅源电压，随式定义参数。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | The operating principle is described | the principle follows | 单句换挡，从选型切到推导。篇幅紧可与下一句合并。 |
| S2 · p2左 | For a DTMOS transistor operating | the current can be expressed | 先给工作区与端接条件，式 (1) 后就地定义变量和出处。 |
| S3 · p2左 | Re-arranging Eq. (1) yields | rearranging yields VGS | 用变形动作承前式，读者知道下一式是为了显出哪个量。 |

### P3 · p2左 A

单独解释温度降低时阈值项、对数项对栅源电压的影响，确认负温度系数。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Consequently, VGS exhibits a complementary-to-absolutetemperature | VGS exhibits a negative temperature coefficient | 先给温度系数方向，再说阈值项和对数项怎样共同决定。单段只作一次物理解读。 |

### P4 · p2左 A

相同电流下选一对尺寸不同的 DTMOS，差分电压给出正温度系数。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | On the other hand, a proportional-to-absolute-temperature | a pair generates a PTAT voltage | 用另一支路补相反温度系数，器件名和 Fig. 2a 贴在一起。 |
| S2 · p2左 | Under this condition, ∆VGS linearly | the difference scales with temperature | Under this condition 回指等电流，后接式 (3)，让公式的成立前提留在同一句。 |

### P5 · p2左→右 A

用电阻加权合成两种电压，给出基准表达式。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Afterwards, the CTAT (VGS) and PTAT | the network combines the two voltages | 把已定义的两个量并列为输入，写加权方式、抵消目的，再出式 (4)。 |

### P6 · p2右 A

同型电阻抑制共同漂移，再沿等电位、等电流和镜像路径解释 Banba 架构里替换了什么。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | To further suppress the temperature-induced | matched resistors limit drift | 目的先行，点名三只电阻、同型材料和匹配属性，回应实现误差。 |
| S2 · p2右 | Consequently, the weighting of the PTAT | ratios set the weights | 从共同漂移相消推到比值控制，再接数字编程能做什么。 |
| S3 · p2右 | At the circuit level, the DTMOS-based | the loop equalizes the node voltages | 用 At the circuit level 从比例关系转到两个节点和器件，末尾指 Fig. 2a。 |
| S4 · p2右 | Based on the Banba architecture | we replace the BJT core | 先向既有架构交代来源，再让 we 承担具体替换动作。 |
| S5 · p2右 | Accordingly, the PTAT and CTAT | the branches convert voltages into a reference | 沿电阻和镜像路径读回前式，收束理论到实现。 |

### P7 · p2右 A

用布局、失配、噪声约束说明 1∶8 尺寸比与 500 nA。区分 77 K 设计零温漂点和流片后修调点，再交代 4 位电阻阵列与输出目标。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | Alongside the zero temperature-coefficient (TC) | dimensions and bias are optimized | 先承认温漂目标，再补功耗、面积两个并列约束。 |
| S2 · p2右 | Specifically, the DTMOS pair sizing | the pair uses a 1∶8 ratio | 给具体取值，用末尾两个后果说明为何这个比例合适。 |
| S3 · p2右 | Meanwhile, the drain current is set | the current is set to 500 nA | 给设定值和风险下限，说明离失配与噪声影响区域还有多少余量。 |
| S4 · p2右 | In addition, the resistor network | the network sets the zero-TC point | 先报设计温点，在补充说明中把流片后修调点分开。 |
| S5 · p2右 | To ensure the intended temperature | resistors use weighted arrays | 用覆盖整个温区的目标引出硬件位数和段结构。 |
| S6 · p2右 | As shown in Fig. 2(b) | switching adjusts the resistance | Fig. 2b 先定位，再讲数字控制改变哪个量及可补偿哪些偏差。 |
| S7 · p2右 | Finally, the target output reference | the output target is 500 mV | 用 target 结束规格选择，保留与实测值的区别。 |

### P8 · p2右→3左 A

指出上电可能卡在零电流，按比较、注入、建立、断开的时间顺序说明启动电路。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | As mentioned above, the increased | higher VTH may trap the loop | 回扣前文约束，新增上电时可能出现的具体失效状态。 |
| S2 · p3左 | To tackle this challenge, a startup | a startup circuit is introduced | 短句直接给应对模块，不在同句展开全部器件。 |
| S3 · p3左 | As shown in Fig. 2(a) | a divider provides the startup reference | Fig. 2a 后给参照的产生和比较对象，沿节点走一遍。 |
| S4 · p3左 | In this regard, when the initial | the comparator drives the injection path | when 条件先界定上电状态，接连续动作至脱离零电流。 |
| S5 · p3左 | Once the reference settles, the comparator | the branch turns off | Once 写明退出条件，闭合启动过程并给依据。 |

### P9 · p3左→右 B

由空载基准推进到变负载稳压，给出冷量、负载电流和电容约束。解释误差放大、功率管、补偿与可调尾电流，再用带宽、相位裕度、极零点及跨导关系引入温度。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | While the VR circuit focuses | the LDO must preserve stability under load | While 先接前一小节已解决的基准，再突出变负载带来的新增要求。 |
| S2 · p3左 | Accordingly, the LDO regulator designed | the regulator adopts a feedback loop | 总框架后按角色并列四个关键模块。 |
| S3 · p3左 | The key design objective is to maintain | the objective is to balance stability and response | 单句先规定什么算设计成功，让后面两个指标有归属。 |
| S4 · p3左 | Here, given the restricted cooling | cooling power limits the load | 给冷量前提，随后报电流、电容及超出范围的后果。 |
| S5 · p3左 | To this end, Miller compensation | compensation and trimming regulate the loop | 把两种手段并列，与前句的温区任务相接。 |
| S6 · p3左 | As shown in Fig. 3(a) | CM and RZ shape the response | 定位 Fig. 3a 后点名元件和它们改变的量。 |
| S7 · p3左 | Particularly, the stability of the compensated | bandwidth and phase margin govern stability | 先给两个判断量再出式组 (5)–(7)，where 负责符号。 |
| S8 · p3右 | Here, considering that the phonon | reduced scattering raises mobility | 从误差放大器回到器件物理，准备给出温度影响。 |
| S9 · p3右 | Under the constant overdrive condition | higher mobility increases transconductance | 先限定同过驱动，再给式 (8) 和参考来源。 |

### P10 · p3右 B

逐项追踪带宽、非主极点和零点移动，解释相位裕度提高为何也可能拖慢负载瞬态。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | According to Eqs. (5)–(7), the boosted | the poles and zero shift differently | 先引式号，再对照哪些频率升、哪个降。 |
| S2 · p3右 | Moreover, to first-order approximation, the enlarged | a first-order estimate predicts higher margin | 把近似等级放在结论前，保留模型适用条件。 |
| S3 · p3右 | It is worth mentioning that although | excessive margin slows the response | 同一指标从有利走到过量的后果，成为下一段的直接理由。 |

### P11 · p3右 B

选择误差放大器偏置电流，说明它对带宽与其余极零点的灵敏度不同。最后落到 4 位 NMOS 支路和流片后校准。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | To address this issue, a folded-cascode | a tunable amplifier is used | 用具体可调器件接住响应迟缓。 |
| S2 · p3右 | The EA bias current sets | bias shifts the bandwidth | 从偏置走到跨导再到带宽，以式 (5) 回查方向。 |
| S3 · p3右 | Because the non-dominant pole and the compensation | other frequencies are less sensitive | Because 后解释另一组量由谁主导，才有选择性调节依据。 |
| S4 · p3右 | As a result, the EA | bias can tune the phase margin | 把前两句合并成对调节变量的选择。 |
| S5 · p3右 | As shown in Fig. 3(b) | a 4-bit array implements the trim | Fig. 3b 加硬件名称，给出读者可实现的形态。 |
| S6 · p3右 | By digitally selecting different current | selecting branches enables calibration | 用操作动作收尾，明确制造后还能补偿什么，后面交给验证。 |


## R09　JEDS · 2025　统计模型与 PDK

[II. Cryogenic CMOS Device Modeling](<../assets/library.html#open/Generic Cryogenic CMOS Device Modeling and EDA-Compatible Platform for Reliable Cryogenic IC Design.pdf>)

### P1 · p2左 A

从 42 颗芯片选室温接近工艺均值的代表片，给平台、仪器、温频范围和多尺寸直流、射频测量。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Fig. 1 outlines the general | Fig. 1 outlines the flow | 图作主语，一次报出整节的输入和目标。 |
| S2 · p2左 | With the help of the Automatic | a representative die was selected | 先给筛选手段，再说明典型的判据、分母和工艺，句尾落在 Fig. 1a。 |
| S3 · p2左 | Equipped with Lakeshore cryogenic probe | we built a test platform | 仪器作为条件放前，主句给平台，温度与频率范围压在后面。 |
| S4 · p2左 | Accordingly, systematic device DC/RF measurements | measurements span the design space | 承接平台，用温度与尺寸两个轴说明数据覆盖，末尾接 Fig. 1b。 |

### P2 · p2左→右 A

把实测和物理关系转成跨温、跨尺寸模型卡，补高频外部元件和基于全体样本的随机量。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Based on the experimental dataset | model cards represent device behavior | 先交代实测与物理依据，再用目的从句强调同一套参数覆盖的范围。 |
| S2 · p2右 | Concurrently, considering that the layout-dependent | we calibrated the external components | 转到高频路径，先说明不可忽略的因素，再点校准对象和等效网络。 |
| S3 · p2右 | Besides, in order to evaluate | a statistical card was developed | 先写评估工艺波动的目的，再把随机变量与 42 颗样本接上。 |

### P3 · p2右 A

补电阻、电容、互连并接入 PDK，说明仿真可用范围与后续章节安排。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | In addition to the front-end-of-line | BEOL elements were characterized | 把已有前端工作放在句首，添加后端量和它们影响的仿真环节。 |
| S2 · p2右 | Afterwards, the SPICE models of transistors | the models enter the PDK | 短句合并两支输入，输出变成一个可用的库。 |
| S3 · p2右 | As a result, our established | the platform extends the design range | 总称平台接上库，列可覆盖的轴，给出设计端的低温边界。 |
| S4 · p2右 | In the following sub-sections, cryogenic | the following subsections detail the work | 长节才加导航，按模型、统计、验证预告。 |

### P4 · p2右 B

将本征 I–V 与内部电容、布局相关外部网络分开，指出对高频指标的不同影响。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | In order to construct a comprehensive | a comprehensive model requires characterization | 用目标引出逐元件表征的必要性，结尾指 Fig. 2。 |
| S2 · p2右 | This all-encompassing cryogenic model comprises | the model comprises two parts | 同一句并列本征和外部网络，分别讲覆盖的物理量。 |
| S3 · p2右 | To accommodate such a temperature-dependent | the key parameters require changes | 从工作条件变化过渡到局部修正，末尾提醒下面要分项。 |

### P5 · p2右→3左 B

从实测的阈值、迁移率和亚阈值摆幅变化，提出对 BSIM4 的三处修正并回指前作。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2右 | Specifically, for the intrinsic device | we characterize the DC behavior | 先限本征直流，再以并列方式点出阈值、迁移率、摆幅三个变化方向。 |
| S2 · p2右 | Based on the low-temperature device | we quantify the correlations | 把定性趋势推进到可进模型的关系。 |
| S3 · p2右 | Subsequently, we have proposed a modified | we modify three BSIM terms | 总报三处修改，图内表和引用同时锁定位置与既有来源。 |

### 条1 · p3左 B

费米势、耗尽区与冻析引出几何和体偏压项。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | In general, the change of bulk | carrier density and depletion affect VTH | 两个物理原因并列，插入短解释分清费米势与几何路径。 |
| S2 · p3左 | Accordingly, we have introduced the temperature-driven | we introduce geometry terms | 把上一句的几何后果写成具名宽、长修正项。 |
| S3 · p3左 | Besides, the carrier freeze-out effect | freeze-out alters the body effect | 补入另一条机制，逐步接到体偏压项。 |
| S4 · p3左 | The comparative plots of the threshold | Fig. 3 compares the two models | 把原模型偏离和新模型覆盖写成平行判断，句末给图号。长插语宜拆开。 |

### 条2 · p3右 B

用散射与尺寸限制解释低温迁移率，给出半经验修正来源。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | The drain current in the MOSFET | mobility governs the current | 给迁移率一个读者已关心的电流后果。 |
| S2 · p3右 | Given that both the ionization | we use a semiempirical model | 先写散射和尺寸限制，再给方法及详见何处。 |
| S3 · p3右 | As highlighted in Fig. 4 | the modified model follows both mobilities | Fig. 4 先行，指出两种迁移率与原模型能覆盖的较窄温区。 |

### 条3 · p3右→4左 B

说明深低温下摆幅趋于饱和，提出有效温度写法和可能成因。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | Instead of a simple linear | the swing saturates | 先说观察偏离线性预期，限定节点和温区，原因仅作可能解释。 |
| S2 · p3右 | In this regard, as elaborated | an effective temperature enters the model | 交代前作、表达式和参数位置，再指 Fig. 5 的拟合。 |

### P6 · p4左→右 B

合并三处修改，标定模型卡。定义 RMS 归一化方式并给代表片尺寸范围内的平均拟合误差。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | With the aforementioned modifications based | we fit the revised card | 回收三个分项，给拟合参照。 |
| S2 · p4左 | As a result, the modified | the model reproduces transfer curves | 先报样本范围和误差水平，再说明 RMS 计算及 Fig. 6b，读者可核对分母。 |

### P7 · p4右 B

交代 36 个多指器件的 S 参数、矩阵转换、校准去嵌和 Cold-FET 提取。解释电感为何近似固定。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | In order to capture the temperature | we measure S-parameters | 目标限定为外部 RC，随后给频率范围、器件数和版图。 |
| S2 · p4右 | Afterwards, the measured S-parameter data | the matrices yield parasitic terms | 按数据转换和提取顺序写两个动作。 |
| S3 · p4右 | Meanwhile, temperature-dependent Short-Open-Load-Through (SOLT) method | calibration removes setup effects | 列方法后说明针对哪几种非器件贡献。 |
| S4 · p4右 | Besides, it is noted that the passive | inductances are treated as constants | 观察到弱温度依赖再作简化，交代模型取舍。 |

### P8 · p4右→5左 B

对比各电阻、布线电容和结电容的温度特性。解释哪些建温度项、哪些近似不变，最后给模型覆盖。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | Fig. 7 summarizes the changes | Fig. 7 summarizes R and C | 图先定参量和自变量，避免在曲线里迷路。 |
| S2 · p4右 | Owing to the structure of the multi-finger | the resistances have metallic behavior | 从器件组成解释电阻为什么随降温减小。 |
| S3 · p5左 | Experimentally, by adopting the Cold-FET | the measured curves admit a fit | 说明提取途径，再给经验关系和系数依赖。 |
| S4 · p5左 | In view of the RF | the capacitances fall into two groups | 先给分组标准，读者预期后面各有一句。 |
| S5 · p5左 | On the one hand, the metal | routing capacitances change little | 写近似不变的对象，用几何与介质条件解释。 |
| S6 · p5左 | On the other hand, the diffusion | junction capacitances vary with temperature | 转到温敏项，给修正函数与参数含义。 |
| S7 · p5左 | Therefore, after accomplishing the data | the library covers a defined domain | 以拟合完成为前提，按长度、温度、频率三轴收尾。 |

### P9 · p5右 C

从 EDA 输入讲到统计模型卡，分清芯片间变化与同片局部失配。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5右 | In the standard EDA simulation | model cards and netlists feed the simulator | 定义常规输入与输出，帮助设计者理解统计量插在哪里。 |
| S2 · p5右 | In addition to the individual | simulation needs variation data | 从单器件扩展到制造波动，点出要与流片结果一致的原因。 |
| S3 · p5右 | To meet the requirement of a solid | we separate global and local variation | 给全体测试数据，平行定义两类波动，句尾指 Fig. 8。 |

### P10 · p5右→6左 C

对 42 颗芯片看转移曲线，再按四类尺寸读阈值分布，最后给器件集合的温度变化。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5右 | To exemplify the evolution trend | we record curves across dies | 先给统计目的和样本单位，42 颗芯片作为分母。 |
| S2 · p5右 | As depicted in Fig. 9 | the curves diverge | Fig. 9 前置，点出小尺寸低温时差异更明显。 |
| S3 · p5右 | Quantitatively, Fig. 10 summarizes the probability | Fig. 10 summarizes distributions | 从肉眼可见差别转向概率密度，四角尺寸逐个说明。 |
| S4 · p5右 | It is clear that the global | the distributions broaden | 明确哪一统计量随什么改变，再给短沟道条件。 |
| S5 · p6左 | By further counting 242 devices | the set contains 242 devices | 换到器件计数后才报总体变化和两端温度，避免与芯片数混淆。 |

### P11 · p6左 C

由差分电路对匹配的需求转到 50 对晶体管，比较两温下 Pelgrom 斜率。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6左 | Moreover, since the differential pair | mismatch affects differential pairs | 先给差分电路的使用后果，解释为什么另测局部失配。 |
| S2 · p6左 | Therefore, to examine the local | we extract thresholds from pairs | 目的前置，接配对数、来源和尺寸范围。 |
| S3 · p6左 | As displayed in Fig. 11 | both sets follow the area scaling | Fig. 11 先给共有规律，再转到斜率变化及作者的解释。 |

### P12 · p6左→右 C

把温度相关的离散与失配系数放回阈值随机表达式，逐个解释随机变量。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6左 | Based on these quantitative variation | we add random variables to the card | 把全局和局部统计合成模型文件的变化。 |
| S2 · p6左 | For example, we have introduced | the threshold model incorporates two coefficients | 用一个变量示范写回模型的形式，式后给随机量定义。 |
| S3 · p6右 | It is worth mentioning that such | the size dependence may be specific | 用 may 限定对观测来源的判断，标出与既有模型的关系。 |

### P13 · p6右 C

用 1000 次 Monte Carlo 看联合变化，交代手工探针台只支持 10 K、298 K 充分统计。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6右 | Finally, Fig. 12 illustrates the tracking | Fig. 12 displays simulated tracking | 句首给图和模拟次数，括注包括哪两类变化。 |
| S2 · p6右 | Here, we need to point | the setup limits the available temperatures | 直说手工测量限制以及统计充分的两个温点。 |
| S3 · p6右 | To further investigate the variation | other temperatures require a new test structure | 把缺失条件改写成明确的下一步技术需求。 |
| S4 · p6右 | Nevertheless, the statistical study in this sub-section | the study can guide sizing | 在已测范围内给使用者一个仍然可做的设计选择。 |

### P14 · p6右→7左 D

由互连延迟、偏置和布线需要引出后端测量，分金属化电阻、阻硅化电阻与金属层讨论。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6右 | In addition to MOSFETs, the delineations | BEOL behavior matters for design | 接回器件之外的对象，列出受影响的时序与版图选择。 |
| S2 · p7左 | Accordingly, Fig. 13 presents the temperaturedependent | Fig. 13 presents passive devices | 短句交给总图，预告按元件读。 |
| S3 · p7左 | As the base temperature gradually | metallized resistors decrease | 温度方向前置，材料与趋势对应 Fig. 13a。 |
| S4 · p7左 | In stark contrast, their nonmetallized | other resistors vary less | 同一轴换材料，紧接偏置用途和 Fig. 13b。 |
| S5 · p7左 | Meanwhile, all interconnecting metal layers | metal layers show lower resistance | 补金属层、变化幅度、低温端和 Fig. 13c。 |
| S6 · p7左 | Such a salient feature could | the change could improve efficiency | 用 could 把系统后果标成预期。 |

### P15 · p7左 D

另述 MOM 电容在温区内近似稳定及其参考用途。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p7左 | Additionally, Fig. 13d reveals that the MOM | MOM capacitance remains stable | 把最后一个例外独立成段，Fig. 13d 和稳定参考用途紧挨着。 |

### P16 · p7右 E

检验跨导、输出特性和输出电导。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p7右 | The validation of the proposed | this subsection validates the model | 用导航短句切换任务。短稿可将它并入下一句。 |
| S2 · p7右 | First of all, we have | we test derivatives and output curves | 并列三类验证量，点明偏置变化。 |
| S3 · p7右 | As summarized in Fig. 14 | Fig. 14 summarizes agreement | 把多种曲线合成设计适用性的判断。新稿可进一步指明误差区间。 |

### P17 · p7右 E

由阈值与电流的均值解释参考点，再比较不同温度下的相对偏差。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p7右 | Next, to minimize the device | we use mean values as references | 先给控制波动影响的目的，再指 Fig. 15 的选点。 |
| S2 · p7右 | Under such circumstances, although the deviceto-device | the relative error rises slightly | 让步从句承认低温波动增大，主句给两端误差界及 Fig. 16a。 |

### P18 · p7右→8左 E

将已验证的迁移率、阈值、寄生阻容代入跨导和截止频率，和电流增益提取值比较。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p7右 | Furthermore, given that the intrinsic | gm and cutoff frequency follow equations | 先引关系与文献，式后只定义新出现的量。 |
| S2 · p8左 | Accordingly, by successively substituting the temperaturedependent | substitution reproduces the frequency trend | 将前面各模型代回同一公式，交代实验值如何独立提取，指 Fig. 16b。 |

### P19 · p8左 E

将模型带入 1501 级环振和带隙基准，核对后仿与流片测量。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p8左 | Furthermore, the accuracy of our | validation extends to circuits | 用层级变化开新段，提示验收对象变化。 |
| S2 · p8左 | In particular, according to the cryogenic | we design two test circuits | 举出环振和带隙基准，说明目标工作范围。 |
| S3 · p8左 | Fig. 17 justifies that the post-layout | Fig. 17 compares simulation and silicon | 把模型、后仿和实测的关系接回整节目标。写新稿时宜直接给差值或范围。 |


## R10　ISCAS · 2026　低温 VLSI 流程

[II. Cryo-VLSI Design Flow and Database](<../assets/library.html#open/Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing.pdf>)

### P1 · p1右

先交代常规 VLSI 从数据库、逻辑、物理实现到验证的分工，再指出哪一层输入随温度改变。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p1右 | In general, a well-established VLSI | a design flow transforms descriptions into chips | 一般流程先用一个转换动词定义，再按阶段列已有环节并给来源。 |
| S2 · p1右 | Considering that the low-temperature electrical | different device behavior calls for adaptation | 条件放前，常温与低温差异导出为何必须改流程。 |

### P2 · p1右

从多温多尺寸模型到 SPICE、单元、网表，再经低温 RC 文件、布线和寄生提取走到时序检查与回改。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p1右 | In this regard, Fig. 1 | Fig. 1 illustrates the flow | 承接上一段的改造要求，把新流程一次定位。 |
| S2 · p1右 | It begins with the development | it begins with a model | It 指流程，先给数据源、两个工艺层次和尺寸温度界限。 |
| S3 · p1右 | Based on this database, the SPICE | the deck is updated and integrated | Based on 接回上句数据库，被动并列动词说清更新并接到哪里。 |
| S4 · p1右 | These cells are then embedded | these cells enter the design flow | 把上句的产物移作本句主语，列沿用工具，句尾落到新网表。 |
| S5 · p1右 | Furthermore, the physical design phase | physical design uses cryogenic RC files | 切到物理设计分支，说明低温寄生如何进入布线。 |
| S6 · p1右 | Afterwards, a comprehensive parasitic extraction | extraction and timing checks follow | 用两个并列动作结束实现环节，目的落在验证。 |
| S7 · p1右 | Accordingly, this closed-loop verification process—iterating | iteration checks the specifications | 把整段动作压缩成回改与检查，限定在流片之前。 |

### P3 · p2左 A

指出原模型在低温遗漏的效应，明示沿用前作的建模步骤。在 28 nm 上核对 10–298 K 的器件曲线与尺寸覆盖。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Standard EDA simulations rely on | existing cards miss cryogenic effects | 先写工具依赖，再写旧输入遗漏哪些现象。将问题落实到模型卡。 |
| S2 · p2左 | Following the same modeling process | we construct a FEOL model | 先指明继承的建模方法和文献，再写本稿工艺与所测指标。 |
| S3 · p2左 | As validated in Figs. 2a-2b | the model tracks the transfer curves | Fig. 2a/b 前置，主语换回模型，随后报极性和温度。 |
| S4 · p2左 | The model's accuracy is further | RMS quantifies accuracy | 接着给 Fig. 2c/d 的全组误差和适用尺寸，把“看起来贴合”变成范围判断。 |

### P4 · p2左→右 B

补互连电阻、结电容和 MOM 电容。逐一说明随温度下降、改变及基本稳定的量，再写回 RC 文件。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | In addition to FEOL device | Fig. 3 summarizes BEOL behavior | 先总览后落到 3a 的金属层和电阻变化。原印刷句用逗号连接两层，新稿宜断句。 |
| S2 · p2右 | Furthermore, as shown in Fig. 3b | junction capacitance decreases | Fig. 3b 后接观察、原因和可能影响三个层次，设计后果按预期写。 |
| S3 · p2右 | Meanwhile, Metal– Oxide–Metal (MOM) capacitors | MOM capacitance remains stable | 并列另一个电容量，特意留下近似不变项，限定需要更新的对象。 |
| S4 · p2右 | Based on these characterizations, BEOL-aware | the adjustments enter the RC files | 回指实测，把趋势写成文件层面的动作。时序收益另给数据。 |


## R24　JQE · 2026　跨温区光电二极管

[II. Device Structure and Fabrication](<../assets/library.html#open/Cryogenic to Room-Temperature Characterization of Modified Uni-Traveling-Carrier Photodiodes.pdf>)

### P1 · p2左→右

沿外延生长顺序写层厚与掺杂。cliff 层增强界面附近电场，渐变层缓和势垒，梯度吸收层辅助输运。转到减反膜和 AlN 倒装，末句给能带与电场计算条件。

| 句序 | 原文定位 | 英文主干意译 | 这一句如何推进 |
|---|---|---|---|
| S1 · p2左 | Fig. 1(a) shows the epitaxial | Fig. 1a shows the layer stack | 直接以图起笔，标明材料体系和读者要看的掺杂分布。 |
| S2 · p2左 | The epitaxial layer structure was grown | the stack was grown | 接住上一句的结构名，用被动语态压缩衬底和生长方法。 |
| S3 · p2左 | The structure begins sequentially with 900 | the stack starts with a contact | 先定生长方向和起点，数值紧靠对应层。 |
| S4 · p2左 | A 900 nm lightly n-doped | a drift layer is followed by a cliff layer | 用位置关系接下一层，给关键层增加电场作用说明。 |
| S5 · p2左 | In addition, two InGaAsP grading | grading layers smooth the barrier | 数量、插入位置和目的在一句里对应，读者知道为何多这两层。 |
| S6 · p2左 | Then, a partially depleted absorber | the absorber creates a graded field | 按组成分解吸收层，数值放在结构旁，末尾回到电子输运。 |
| S7 · p2左 | Again, two p-doped InGaAsP grading | grading layers smooth the offset | Again 标识另一侧同类处理，重复去处，省略已讲原理。 |
| S8 · p2右 | Finally, 100 nm heavily p-doped | blocking and contact layers are deposited | Finally 只结束外延顺序，随句标来源。后面转到器件加工。 |
| S9 · p2右 | In order to increase the absorption | a coating reduces reflection | 把光学目的前置，接厚度、目标波长和工艺。 |
| S10 · p2右 | The schematic diagram of flip-chip | Fig. 1b depicts the assembly | 用新面板切换观察尺度，由材料走到安装。 |
| S11 · p2右 | Flip-chip bonding process is implemented | gold contacts bond the device to the pads | 把上句抽象的倒装还原成两端对象和连接动作。 |
| S12 · p2右 | Fig. 1(c) shows the band | Fig. 1c shows simulated profiles | 回用首句图式结构，补足电压、温度和模拟工具。读完知道计算在哪个条件成立。 |
