# 第五部分与收尾逐句对读　Chang He 署名六篇

[第五部分与收尾的句法与仿写](section-five.md) · [图文重点](section-five-focus.md) · [期刊段落](section-five-journals.md) · [会议段落](section-five-conferences.md) · [其他通讯样本](sentence-five-kou.md)

按论文、段落和句子在段内的顺序读。第一列定位句子开始的页栏，第二列为句首片段，合并断词、上下标和行间空格。第三列是为教学压缩的英语句法提示，省略细节，有时调整语态。第四列给写作解读与迁移时的提醒。原文时态、从句、数值一律回 PDF 核查。公式引导语连同公式及 where 的说明一起算，分号连接的分句不拆。P 是真实第五部分，终为之后的结论，补为已在第四部分结束的原段复读。补读沿用原定位，专看结尾如何取舍证据。R04 的附录是换算和标题式引语，另见期刊段落。R10 末尾的资助句单独标注，未计入科学论证。

## R12　EDL · 2026　低阈值工艺

[V. Conclusion](<../assets/library.html#open/Sub-0.2 V-VTH Cryo-CMOS Technology via Halo Implantation and Metal-Gate Engineering.pdf>)

第四节最后把驱动余量换算成 610 MHz 同频环振功耗。结论退回器件端，选一项容易复查的低压能力来解释这项系统收益为何可能。

### P1 · p3右

第 1 句定 28 nm 低温工艺。第 2 句列 SS、阈值和开启电流，用 allow 连接低压工作和开关比。第 3 句以阈值调节作主语，点出漏电和过驱动的取舍，再用 may 限定应用。

无直接图号。参 Fig. 3d 的开关比、Figs. 4–5 的工艺对照和 Fig. 6 的环振仿真。 〔图表页 p2、p3〕 结论保留 77 K、最高 10⁷。前文给 0.6 V。用同温 uLVT/RVT 对照解释电压余量，同频环振说明影响。器件实测与环振仿真分句写。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | In conclusion, we have demonstrated a 28nm | In conclusion, we have demonstrated … | 完成时明确交付，28 nm 放在工艺名前。形容词只引出下一句的可测特征，单独摘走会显得空泛。 |
| S2 · p3右 | The small-SS, low-VTH, and high-Ion merits allow | The … merits allow for … with … at … | 三个并列名词作原因，allow 接低压能力，with 和 at 分别放开关比上限、温度。看 Fig. 3d 再补供电，切勿把 10⁷ 误作相对提高倍数。 |
| S3 · p3右 | Moreover, the adjustment of the threshold voltage | Moreover, the adjustment of … regulates …, which may … | 用工艺可调量替换笼统的“本工作”。先说漏电和过驱动如何取舍，再让 may 管住系统外推。可将末尾从句独立成句，指代更清楚。 |


## R35　MWSCAS · 2026　物理引导解耦网络提参

[无第五节 · IV. Conclusion](<../assets/library.html#open/Leveraging Physics-Guided Decoupled Neural Networks for Cryo-CMOS Device Modeling.pdf>)

Chang He 一作。第三节最后用环振把参数带进电路，结尾从应用验证回到提参方法，用横表判断工作覆盖了哪些任务。

### 补1 · p4右

先说方法，再让 Table I 给出以往方案各自缺的能力。中句写轻量网络替换了什么，倒数第二句由 101 级环振约束可用性，最后保留 FinFET 迁移设想。

引 Table I。参 Fig. 8 角点和芯片结果、Figs. 4、7 的建模依据。 〔图表页 p4、p3〕 另一个 FCN 也有高自动化。这里的差异是多温、标称与统计、流片核对的组合。表缺同任务用时和误差，结尾不加速度或精度排名。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | This article proposes a physics-guided, decoupled | This article proposes … for … | 两个前置修饰语点明物理引导和解耦，for 落到低温提参自动化。若只能留一行，保留改变了什么和完成什么任务。 |
| S2 · p4右 | As benchmarked in Table I, the methodology | As benchmarked in Table I, … by … | 先给横表，再说分别补上穷举与单温路线的缺项。标称和统计属于能力覆盖，表里另一种 FCN 同样高度自动化。 |
| S3 · p4右 | By substituting traditional scaling equations with lightweight | By substituting … with …, … while … | 前半说用轻量近似替换哪一步，后半并置效率与温度依赖。仿写若缺计时，将效率改写成可数的调用或参数变化。 |
| S4 · p4右 | The practical applicability of this approach | … is validated through …, demonstrating … | 在结尾倒数第二句给 101 级环振和模拟角点包络。这是电路可用性复核，不能据此给全部样本的拟合误差。 |
| S5 · p4右 | This work bridges cryogenic device physics | This work bridges …, while providing a possible … | 收回器件物理和 EDA 两端，把先进工艺和 BSIM-CMG 迁移放在 possible 管辖范围。 |


## R05　TCAS-II · 2026　低温基准源与稳压器

[无第五节 · IV. Conclusion](<../assets/library.html#open/Cryogenic Model-Guided All-CMOS Voltage Reference and LDO for 30-298 K Operation With a 34.5 ppm-K Temperature Coefficient.pdf>)

第三节分别给基准源和 LDO 的特性。终段把两列合并成一条供电应用判断，数字仍逐一对号。

### 补1 · p5左→5右

首句交代低温 PDK 引导设计，第二句用同一模块次序配对温度系数与修调电压，最后以面积和负载能力解释用途。

引 Table I。参 Fig. 5 的修调对比和 Fig. 8c 的负载仿真。 〔图表页 p5、p4〕 55.58、34.51 ppm/K 分属 VR 和 LDO。横比限定同类、温区与修调，0.4 mV/mA 须保留表注所指仿真身份。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | In conclusion, this brief demonstrates cryogenic-PDK-guided | In conclusion, this brief demonstrates … | 短文首句把 PDK 和 VR、LDO 放在同一工作对象中，后文顺序固定。 |
| S2 · p5左 | As summarized in Table I, our | As summarized in Table I, … while delivering … | 先报比较集合和温度系数，再按相同次序给修调后 0.4989、1.199 V。跨文献的最低值须检查类别、温区和缺测项。 |
| S3 · p5右 | With compact footprints | With …, this work offers … | 用面积与负载调整率支持应用。后者据脚注来自仿真，新稿分开写来源，避免与上句实测混读。 |


## R09　JEDS · 2025　统计模型与 PDK

[无第五节 · IV. Conclusion](<../assets/library.html#open/Generic Cryogenic CMOS Device Modeling and EDA-Compatible Platform for Reliable Cryogenic IC Design.pdf>)

第三节末端从失效路径走到修正电路。结论把能定位失效的方法放在平台验证的最后一环。

### 补1 · p9右

把器件表征、统计建模和电路仿真先列成有序任务，再让实测与失配分析说明可信范围，最后用 10 K 建库和设计应用作结。

无直接图号。参 Fig. 18 的阵列电流与 Fig. 19 的原始、修正路径和输出。 〔图表页 p9〕 模型可以帮助定位与改设计。电路前后是否恢复、模型能否跨温描述、是否有实测各自判断，不合并成平台精度百分比。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p9右 | In conclusion, this work elaborates a generic | In conclusion, … encompasses … | 一个总名词带出从表征、模型到电路仿真的交付顺序，后两句分别兑现。 |
| S2 · p9右 | Both the temperature-dependent DC and RF | Both … and … support … | 并列直流射频测量与变异失配分析。重写时用 support 或 constrain 说明模型受到哪些证据约束，少用笼统保证。 |
| S3 · p9右 | By extending the PDK library to the T | By extending … to …, we demonstrate … | 将 10 K 库扩展放在句首，以模拟和数字设计作落点。可把后半泛化用途删去，留下改后功能这件有图可查的事。 |


## R10　ISCAS · 2026　低温 VLSI 流程

[V. Conclusion](<../assets/library.html#open/Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing.pdf>)

第四节的时序图给频率上限，表格给相同频率下的功耗。把这两件事留在同一句，用两个条件各自约束一个收益。

### P1 · p4右

第 1 句由器件与互连数据、库合成设计流程。第 2 句把处理器、77 K 仿真和两项结果放在一起。第 3 句移向用途。同行接排的资助句单列为编辑信息。

无直接图号。参 Fig. 8 和 Table I。 〔图表页 p4〕 等供电时最高频率约升 33%，250 MHz 时功耗约降 10.8%。不要把两个工作点写成同时达成。对照是两套温度和设计配置，不能单独归功于某一项建库操作。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | This work has successfully established and demonstrated | This work has established …, incorporating … | 完成时总领整套流程，分词短语列器件、互连与库三层。原页作 BEOF，仿写按前文核回 BEOL，可删 successfully。 |
| S2 · p4右 | The efficacy of this methodology has been | The flow was evaluated on … / At …, simulations showed … or … | 原文一个长句兼放载体、证据与两个条件。借用信息次序，拆开 with 和 unveil 混接的谓语。分别用 at the same supply voltage 和 at 250 MHz，保留仿真身份。 |
| S3 · p4右 | The developed methodology also establishes a foundational | The developed methodology … for … | 用前句主角接应用。原文列多种场景，新稿优先写与本次温度和设计约束直接相连的一种。 |
| S4 · p4右 | This work was supported in part by | This work was supported … | 资助说明与结论连排。算作版面上的一句，科学结论到 S3 为止。新稿按投稿模板另置，资助信息须由作者确认。 |


## R24　JQE · 2026　跨温区光电二极管

[V. Analysis and Discussion → VI. Conclusion](<../assets/library.html#open/Cryogenic to Room-Temperature Characterization of Modified Uni-Traveling-Carrier Photodiodes.pdf>)

第四节在 1 mA 下给出多温多偏压的频响。第五节追问带宽受 RC 还是渡越时间限制，利用零偏压作参照。第六节先回顾实测，再给下一版结构方向。

### P1 · p4右→5左

点出整温区仿真的困难，将低温参数稀缺、高注入下收敛困难落实到方法选择。改用 S 参数提取，再用物理解释趋势。

无直接图号。参 Fig. 8 的待解释趋势及 Fig. 9 的证据入口。 〔图表页 p5〕 比较的是解释路径的可信条件。指出常规处理受限的环节，接一个手里已有的可测量量。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | A comprehensive numerical simulation of the device | A comprehensive … presents … | 从上节的整温区曲线提出分析难题，先点任务尺度，下一句才点工具。 |
| S2 · p5左 | While tools like Silvaco TCAD provide powerful | While …, their accuracy … is limited by … | 承认工具能给的信息，将限制落到低温参数与收敛两件可核查的事。保留高注入条件，勿泛化到所有 TCAD。 |
| S3 · p5左 | Given these fundamental limitations, our analysis pivots | Given …, we employ … and interpret … | 并列两个动作。先从 S 参数提取渡越限制带宽，再解释温度趋势。下方 A、B 按此顺序展开。 |

### P2 · p5左

A 从 S₁₁ 与暗态、光照条件入手。先交代拟合、等效电路和频段，再按接触、波导和有源层定义元件。

引 Fig. 9a、9b–d。电路在上，−5 V 下的 5、77、300 K 拟合在下。 〔图表页 p5〕 同一器件、同频段内看实测与拟合，支撑下一步估算。拟合吻合本身不能证明参数唯一。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | In order to study the bandwidth limiting | In order to study …, … was measured using … | 目的、可测量量 S₁₁ 和矢量网络分析仪同句，让读者知道选择这个端口量的原因。 |
| S2 · p5左 | Given the photocurrent-dependent bandwidth characteristics of the | Given …, both … and … | 用光电流依赖性解释为什么要设暗态和光照两组。 |
| S3 · p5左 | The parameter fitting was performed using Advanced | The parameter fitting was performed … using … | 软件负责拟合，Fig. 9a 给等效电路，引用说明模型来源。三种信息各有作用。 |
| S4 · p5左 | The measured and fitted (smooth line) S11 | The measured and fitted … are presented … | 并列实测与拟合，锁定 10 MHz–30 GHz、−5 V。分面温度按图注读，先检查覆盖范围。 |
| S5 · p5左 | In the equivalent circuit model, Rs represents | In the equivalent circuit model, … represents … | 按接触电阻、体电阻和金属接触寄生电容逐项接回实体。 |
| S6 · p5左 | Lcpw and Ccpw represents the inductance and | … represent the inductance and capacitance … | 把同一共面波导的 L、C 组成一对。原句复数主语，仿写用 represent。 |
| S7 · p5左 | Ca and Cj denote the capacitance of | … denote … | 由外部寄生移到吸收层、漂移层的两个电容，顺序供下句复用。 |
| S8 · p5左 | Correspondingly, Ra and Rj represent the resistance | Correspondingly, … represent … | 平行定义两个电阻。图内符号和正文次序一致，下一段可直接谈 RC 限制。 |

### P3 · p5左→5右

把提取的参数转成 RC 限制带宽，与器件总带宽同轴比较，给经验式 (3) 和变量解释，最终缩小到渡越过程。

引 Fig. 10。参 Fig. 8 的测量。 〔图表页 p5〕 28 μm 器件的 RC 曲线随温度变化小。以同偏压、各温度之间的差别读图，避免把跨偏压变化也说成很小。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | Following the described methodology, the RC bandwidth | Following …, … was calculated across … | 将拟合参数变为派生量，切换到偏压与温度扫描，Fig. 10 负责交叉检查。 |
| S2 · p5左 | Tiny variance is shown in the RC | … varies little … | 先给最短观察句。仿写补全同一偏压下跨温度比较及 28 μm 器件，避免读成不随偏压变。 |
| S3 · p5左 | The transit bandwidth can be estimated through | … can be estimated … where … | 用 estimated 限定经验式 (3)，紧随的 where 依次定义总、RC 和渡越限制带宽。 |
| S4 · p5右 | The results indicate that the transit time | The results indicate that … | 约束到当前器件，提出渡越过程主导，正好给 B 节一个需解释的对象。 |

### P4 · p5右

B 先报 −5 V 的整体趋势与 50 K 附近浅峰，随即给零偏压的近恒定值。由这组差异引出场和材料两个因素。

引 Fig. 11。共用温度轴，同图叠两种偏压。 〔图表页 p6〕 这是提取的渡越限制带宽。0 V 约 4.5 GHz 提供解释必须同时满足的第二个现象。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5右 | The estimated transit-limited bandwidth generally increases with | The estimated …, exhibiting … | 同句写总体趋势和例外，−5 V 下 50 K 附近是浅的局部峰。estimated 随派生量保留。 |
| S2 · p5右 | For zero bias condition, the calculated bandwidth | For zero bias, … | 改偏压就另起一句。约 4.5 GHz 的平坦对照告诉读者温度依赖有条件。 |
| S3 · p5右 | To further investigate the variation of the | To further investigate …, we analyze … | 用两个并列对象预告后文的内部电场和材料本征特性。 |

### P5 · p5右→6左

把阶梯掺杂吸收层的准电场定为分析对象，从受主浓度差引出内建电势，用空间导数得到场，辨明物理区域并读出温度项。

引 Fig. 12、式 (4)–(5)。 〔图表页 p6〕 把准电场与耗尽区电场区分开。公式后写可在后图中检查的变化方向，不停在符号释义。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5右 | The dominant factor in the simulation is | The dominant factor in the simulation is … | 句内限定 simulation，点到阶梯掺杂吸收层的准电场，Fig. 12 是模拟输出。 |
| S2 · p5右 | This field originates from the built-in potential | This field originates from … | 用场的来源界定物理量，辨明不同掺杂区内建电势与耗尽区空间电荷。 |
| S3 · p5右 | For a homojunction with acceptor | For … in thermal equilibrium, … is given by … | 将同质结与热平衡写在式 (4) 前，为温度与浓度比的关系划范围。 |
| S4 · p6左 | The electric field is obtained from the | … is obtained from the spatial derivative of … | 先说对什么求导，再给式 (5)。读者知道空间梯度从何而来。 |
| S5 · p6左 | This expression represents the quasi-electric field associated | This expression represents … | 公式后重指吸收区准电场，提醒读者随后应看场分布的哪一段。 |
| S6 · p6左 | As indicated by Eq. (5), the magnitude | As indicated by Eq. (5), … | 把温度因子翻译成降温时场减弱的方向。若浓度分布也变，下一段需处理。 |

### P6 · p6左

补入不完全电离这个可能影响，再说明分析中主导温度趋势的项。

承式 (5)，无直接图号。参 Fig. 12。 〔图表页 p6〕 把可能的次要修正和主要温度因子分层表述。缺少独立分量测试时不报贡献百分比。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6左 | At cryogenic temperatures, incomplete ionization may slightly | At cryogenic temperatures, … may … | 先接可能改变浓度的低温不完全电离，以 may 限定次要修正。 |
| S2 · p6左 | However, the dominant temperature dependence of the | However, the dominant … arises from … | 在承认修正后给出作者判断的主导项，比较两个机制的分工。 |
| S3 · p6左 | Therefore, the overall reduction of the electric | Therefore, … is primarily governed by … | 把判断投到场的净变化。版面紧时与上句合并，保留降温方向和适用近似。 |

### P7 · p6左→6右

对齐 5 V 反偏的模拟与实验条件，比较弱场吸收区和强场耗尽区。从低场速度近似推出渡越变慢和带宽下降。

引 Fig. 12，参 Figs. 10–11。 〔图表页 p6、p5〕 模拟场分布提供机理支持。把场、速度、时间、带宽按因果方向逐一连上。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6左 | The electric-field distributions shown in Fig. 12 | The … distributions … are simulated under … | 先给 5 V 反偏，说明 Fig. 12 和实验共享条件，标明两种证据来源。 |
| S2 · p6右 | Under this bias condition, the quasi-neutral absorber | Under this bias condition, … compared to … | 同一偏压下对照准中性吸收区与耗尽区的场强，让读者沿空间轴读图。 |
| S3 · p6右 | Therefore, electron transport in the graded absorber | Therefore, … becomes … | 把限制位置从整个器件缩到吸收层电子输运。 |
| S4 · p6右 | Since carrier transport in this low-field regime | Since …, … is approximately proportional to … | 低场是线性近似的前提。用 approximately 保留近似程度。 |
| S5 · p6右 | As a result, attenuation of the quasi-electric | As a result, … leads to … | 将场弱、渡越时间增加和带宽下降连起来。句末回到可与 Fig. 11 对照的量。 |

### P8 · p6右

重述降温时的总趋势和局部峰，分别写场减弱与迁移率峰，末句回到共同作用。

引式 (5) 与文献 [34]、[35]，参 Figs. 11–12。 〔图表页 p6〕 图上约 50 K 的浅峰与文献约 50–70 K 的迁移率峰分开。解释局部偏离比只报趋势更有辨识力。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6右 | Across the investigated temperature range, the device | Across …, … with a shallow peak … | 重开温度趋势。新稿写明从室温降到低温，避免与前面沿升温方向的描述相冲突。 |
| S2 · p6右 | This behavior arises from the competition between | This behavior arises from … | 短句预告两个机制，要求后文分别回答总体斜率与局部峰。 |
| S3 · p6右 | The dominant factor is the weakening of | The dominant factor is …, whose … | 先给式 (5) 支持的温度依赖，把主要趋势放前。 |
| S4 · p6右 | The reduced field increases the electron transit | The reduced field increases … and leads to … | 用上句场强作主语，落到时间与带宽这对可检验后果。 |
| S5 · p6右 | Superimposed on this trend is the temperature | Superimposed on … is … | 倒装把第二种机制推到句末，50–70 K 的迁移率峰来自文献 [34]、[35]。 |
| S6 · p6右 | The interplay between mobility enhancement and field | The interplay … results in … | 两种趋势汇合到实测响应所呈现的局部峰。新稿缺独立分量实验时可用 can account for。 |

### P9 · p6右

考虑空穴浓度和介电弛豫时间，再用几何厚度与渡越时间的关系判断限制项。

无直接图号。承前段的输运分析，参 Fig. 12。 〔图表页 p6〕 一个竞争解释配一个时间尺度判断。保留本器件厚度条件。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6右 | At cryogenic temperatures, incomplete ionization lowers the | At cryogenic temperatures, …, potentially increasing … | 再次提及电离时换了问题，关注空穴浓度和弛豫时间。potentially 使推测有边界。 |
| S2 · p6右 | Nevertheless, because the absorber thickness is limited, | Nevertheless, because …, … remains … | 以吸收层厚度和两种渡越时间的相对大小，说明本结构下空穴输运为何居次。 |

### P10 · p6右

回到 0 V。部分耗尽与扩散主导解释弱温变，最终给渡越带宽和器件总带宽。

无直接图号。参 Fig. 11 的蓝线，对读 Fig. 8 的实测总响应。 〔图表页 p6、p5〕 300 K 降至 5 K，约 4.5 GHz 和约 4 GHz 分属渡越上限与总带宽。末句回答本节开头的问题。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6右 | Under zero bias, the carrier transit time | Under zero bias, … due to … | 回到先前留下的零偏压对照，偏压变更对应部分耗尽和扩散主导。 |
| S2 · p6右 | As a result, variations in quasi-electric field | As a result, … remains …, yielding … | 把约 4.5 GHz 渡越上限与约 4 GHz 总响应按来源分开，句尾保留 300 K 至 5 K。 |

### 终1 · p6右

VI 第一段先报跨温区工作、响应度和射频表现，再压缩等效电路所得的限制项。

无直接图号。参 Fig. 6、Fig. 8、Figs. 9–11。 〔图表页 p4、p5、p6〕 实测响应度超过 0.56 A/W 与模型归因分句，读者能分清结果来源。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6右 | We have demonstrated a MUTC-PD operating across | We have demonstrated …, exhibiting … | VI 先概括实际器件和跨温区能力，选超过 0.56 A/W 作可核验锚点。 |
| S2 · p6右 | The equivalent circuit analysis shows the 3-dB | The equivalent circuit analysis shows … | 切换主语就切换证据类型。等效电路分析得出渡越限制，实测曲线提供输入。 |

### 终2 · p6右

第二段点名原阶梯掺杂吸收层的低温退化，写冻结与电场变化，再提出延长本征区、缩短 p 掺杂段的候选改法。

无直接图号。参 Fig. 12 的场分布。 〔图表页 p6〕 末句以 could 限定。图中没有新版吸收层的同条件曲线，改版收益仍待验证。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6右 | The analysis reveals that the conventional step-graded | The analysis reveals that … | 从器件退到常用吸收层设计。若仅有一种结构，重写时用本样品和温区限定外推范围。 |
| S2 · p6右 | This behavior arises primarily from carrier freeze-out | This behavior arises primarily from … | 将冻结和场分布并提。细看 V 的不完全电离修正与主温度项，仿写按前文证据强弱排序。 |
| S3 · p6右 | For future photodiodes tailored to cryogenic photonic | For future …, … could … by … | 把延长本征区、压缩 p 掺杂区写成可测试的设计建议。could 管预期收益，by 说明依据，下一版需同条件曲线。 |
