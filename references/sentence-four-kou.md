# 第四部分逐句对读　另九篇通讯样本

[第四部分的句法与仿写](section-four.md) · [图文重点](section-four-focus.md) · [期刊段落](section-four-journals.md) · [会议段落](section-four-conferences.md) · [Chang He 六篇](sentence-four-he.md)

按论文、段落和句子在段内的顺序读。第一列定位句子开始的页栏，第二列为句首片段，合并断词、上下标和行间空格。第三列是为教学压缩的英语句法提示，省略细节，有时调整语态。第四列给写作解读与迁移时的提醒。原文时态、从句、数值一律回 PDF 核查。公式引导语连同公式及 where 的说明一起算，分号连接的分句不拆。有编号的假设或条目按原顺序保留。

## R04　JEDS · 2022　射频器件建模

[IV. Conclusion](<../assets/library.html#open/Cryogenic CMOS RF Device Modeling for Scalable Quantum Computer Design.pdf>)

第三节用统一参数核对多器件的 S 参数和 Smith 图。第四节从跨尺寸的拟合结果回溯数据、寄生网络与几何修正，最后给射频设计用途。附录另计。

### P1 · p6右→7左

先说明如何建库，再把分项建模汇成 S 矩阵的尺寸覆盖，最后谈低温噪声研究与设计用途。

无新图。承 Fig. 10 的多器件幅度和 Fig. 11 的复平面，参 Fig. 4 的等效电路。Fig. 11 排在结论续页。 〔图表页 p6、p7、p3〕 参照是真实器件响应。原文没有给统一误差下相对其他模型的降幅，噪声与应用仍需各自证据。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p6右 | In conclusion, by mapping the DC | By mapping …, we created … | 先点测量对象与覆盖，再用完成的数据库承接前文，避免空泛重报背景。 |
| S2 · p6右 | Based on the equivalent RF circuit | Based on …, … have been quantified, and … enables … | 前半说各寄生项如何进入模型，后半说明几何修正如何落实到整组 S 参数。 |
| S3 · p7左 | With a further comprehensive study on | With a further study …, the methodology … | 将仍需研究的噪声放在前提中，再说明可能的射频设计用途。 |


## R13　EDL · 2020　低温栅几何效应

[IV. Conclusion](<../assets/library.html#open/Temperature-Driven Gate Geometry Effects in Nanoscale Cryogenic MOSFETs.pdf>)

第三节以宽窄、长短器件的阈值项和系数收束，第四节把解释变为完整紧凑模型。罕见而有用的写法是主要对照图在结论中第一次被读到。

### P1 · p3右

合并温度与几何修正，用一套参数对照原始 BSIM、修正模型与实测，最后回查迁移率和 n 因子。

引 Fig. 4a–d、回引 Fig. 2。Fig. 4 按极性和几何排四格，各温度颜色一致。原模型、修正模型与实测以线型和点区分。 〔图表页 p3、p2〕 把模型在室温可用、低温偏离的区间摆出来，再说明修改后哪些趋势能复现。高温端正文为 298 K，图标为 300 K。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | Finally, by applying the main points | By applying …, we developed … | 用方法回指第三节，主句交代模型改了哪两个依赖关系。 |
| S2 · p3右 | Based on the macro model framework | Based on …, we convert … | 列出被改写的模型量，统一落到温度和几何。 |
| S3 · p3右 | By using only one set of fitting | By using only …, the model can … in contrast … | 一句锁定一套参数、所有已测器件、温区和原模型的失效条件，句尾图号允许直接核查。正文高温端为 298 K，Fig. 4 图标为 300 K。 |
| S4 · p3右 | Furthermore, both the effective channel mobility | Both … agree with … | 回到第二节提取量，说明曲线相合之外还查了什么。 |

### P2 · p3右

从共同物理原理谈其他工艺和 PDK 的潜力。

无新图，承 Fig. 4。 〔图表页 p3〕 第二段换成可迁移的理由，未在其他工艺上验证的部分保留可能语气。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | Governed by the same operational principle | Governed by …, the approach can … | 用相同原理作为跨技术迁移的前提，不移植本工艺的参数值。 |
| S2 · p3右 | Relevant compact models and process design | Models and kits might … | 用 might 将应用写成有待实现的方向。 |


## R14　EDL · 2026　底钉扎 VCMA-MRAM

[IV. Conclusion](<../assets/library.html#open/12-in Bottom-Pinned VCMA-MRAM Devices With 0.6 ns Switching Speed- 30 fJ-bit Write Energy- and 1014 Endurance.pdf>)

第三节写速度、外加场、循环和写错率。第四节先与同类顶钉扎方案比较，再借 Table I 放入不同存储路线中判断价值。

### P1 · p3右

第一句对照相近器件，第二句扩大到其他技术并保留时间和能量，末句回到嵌入式存储用途。

引 Table I，承 Fig. 4b–d，参 Fig. 2、Fig. 3。表内能量脚注为估算，耐久列多为下限。 〔图表页 p3、p2〕 区分前作 [13]、STT、SOT 和 VG-SOT。不能用两个已测下限推定真实寿命相差几倍。0.6 ns、耐久、最低写错率的测试条件也不同。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | In summary, our structure-engineered VC-MTJ delivers | Our device delivers … compared to … | 同类顶钉扎对照放句末统领多项结果。仿写时在换到另一参照以前结束这句。 |
| S2 · p3右 | As summarized in Table I, our | As summarized …, … while maintaining … | 以比较表扩大参照组，先耐久再速度和能量。下限符号、估算脚注与外场条件不能丢。 |
| S3 · p3右 | These results highlight VCMA-MRAM as a strong | These results highlight … as a candidate … | 从数据转入候选用途，candidate 保留应用成熟度。 |


## R15　JSSC · 2026　免校准级联锁相环

[IV. Circuit Implementation](<../assets/library.html#open/A -251.4-dB FoM Calibration-Free Fractional-N Cascaded PLL With Wideband Oversampling Noise-and-Spur Cancellation.pdf>)

第三节先检验失配容差，末段按抵消深度、开销、校准和带宽对照已有方案。第四节把这些条件落实到电路，再结合解析、仿真和关闭抵消时的对照。实测在第五节。

### P1 · p7左→7右 A

从总图找一级频率和分频，沿信号路径解释电阻求和、调制器时钟、两边沿和二级谐振。

引 Fig. 12 上半图。 〔图表页 p7〕 每个频率都承担一个功能，不能用框图本身证明降低了多少噪声。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p7左 | The top panel of Fig. 12 | The top panel … displays …, which incorporates … | 图作主语，给 100 MHz 参考，再用定语从句接回第三节的抵消方案。 |
| S2 · p7左 | To balance the area and power | To balance …, … is designed …, thus requiring … | 前置面积和功耗的权衡，用一级频率推分频比，让数字有来由。 |
| S3 · p7左 | The second-stage PLL is based on | The second stage is based on … | 短句切到二级，只交代鉴相与滤波两件器件。 |
| S4 · p7左 | The output of DIV1 is fed | The output … is fed … and … summed … | 两个被动动词按信号走向写，明确在哪里合并。 |
| S5 · p7左 | Meanwhile, the DSM is clocked at fDSM | Meanwhile, …, which pushes …, allowing … | 转到并行时钟，解释量化噪声被推到带外的因果链。 |
| S6 · p7右 | Additionally, since PD2 utilizes both the rising | Additionally, since …, …, yielding … | 先交代双沿工作，再写分频动作和中间频率。 |
| S7 · p7右 | Finally, the second-stage LC-VCO incorporates a fourth-harmonic | Finally, … incorporates …, with … | 用最后一个模块提出噪声问题，留到后文解释工作原理。 |

### P2 · p7右→8左 A

将上图的通路换成一个参考周期里的四个边沿，写两支路怎样覆盖、对齐和合并，回扣前节的过采样条件。

引 Fig. 12 下半图，再回上图看频谱间隔。 〔图表页 p7〕 先证信息未漏采，再谈频谱收益。等效采样率与参考时钟分别命名。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p7右 | Governed by the P-OSNSC mechanism, the noise | Governed by …, …, as illustrated in … | 从上一段的结构图切到同图下方的时序，说明噪声信息在哪些边沿。 |
| S2 · p7右 | The main signal waveform, which is designated | The main waveform, which …, serves … and … | 先给图中的波形取名，再并列说明作用和携带的信息。 |
| S3 · p8左 | During one reference cycle (TCKREF), it | During one …, it exhibits … | 用一个参考周期作读图窗口，给两对边沿编号。 |
| S4 · p8左 | To ensure that the auxiliary P-OSNSC | To ensure …, … to generate …, which preserves … | 把设计目的、采样操作和第一对边沿的保留关系连起来。 |
| S5 · p8左 | Meanwhile, since PDC is set to operate | Meanwhile, since …, …, which enables … | 对称写另一支路，点明第二对边沿补上了什么。 |
| S6 · p8左 | After transmitting Phase <0> and Phase | After …, their summed outputs …, hence … | 写两路合成后与主路对齐的对象，交代怎样实现过采样。 |
| S7 · p8左 | As a result, the P-OSNSC path | As a result, … attains … that matches … | 用等效 400 MHz 回答前面的覆盖要求，指定与谁相等。 |
| S8 · p8左 | Moreover, as shown in the top | Moreover, as shown …, … | 回到上半图，说明频率关系如何满足第三节提出的宽带条件。 |

### P3 · p8左 B

从采样推进到增益。列主支路增益、相位要求和求和式，说明哪些设置使两路相消。

承 Fig. 12，式 (8)–(11)。 〔图表页 p7〕 让读者把前节匹配条件对到电阻与反相位置。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p8左 | Beyond oversampling, the gain matching between | Beyond …, … represents another … | 已满足采样要求，再提出增益匹配，明确段落换题的理由。 |
| S2 · p8左 | The noise and spurs generated at node | The noise … has a gain of … relative to … | 先用主支路定义参照量和节点。 |
| S3 · p8左 | To compensate for this gain, the noise | To compensate …, …, where … | 为抵消参照量列两条支路需要满足的关系，并给符号找回图上对象。 |
| S4 · p8左 | In this regard, to achieve a 180◦phase | To achieve …, … is inverted … | 将方程要求的相位差落到电路中的反相位置。 |
| S5 · p8左 | Concurrently, based on Kirchoff’s voltage law | Concurrently, based on …, … | 并列给出电阻求和约束，说明用了哪条定律。 |
| S6 · p8左 | Under such circumstances, by choosing R0 | By choosing …, (10) leads to … | 把等阻值代入一般式，让抵消条件变成可检查的等式。 |

### P4 · p8左→8右 B

回到节点 X 的抵消，解释阻值比、共用电源、重定时和复位校正分别减轻的非理想因素。

引 Fig. 2 和 Fig. 12。前者是早先的模型，后者为结构及时序。 〔图表页 p2、p7〕 末句称 ±10% 增益变化下仍能抵消，所引 Fig. 12 没有对应扫描曲线。引用时需另找直接数据。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p8左 | In this context, broadband cancellation without | In this context, … is accomplished at … | 紧跟推导，结论只指向节点 X。 |
| S2 · p8左 | Notably, the chosen resistor ratio [(R1 | Notably, … provides …, differing from … | 给实际阻值比，解释分频使这里与前文等效模型有何区别。 |
| S3 · p8右 | In addition, to curtail the power-supply | To curtail …, we …, thereby … | 每项措施先写干扰来源，再给供电安排及目的。 |
| S4 · p8右 | Furthermore, to guarantee the correlation between | To guarantee …, … | 沿用目的开头，具体写重定时作用于哪几路波形。 |
| S5 · p8右 | To further improve the circuit robustness | To further improve …, we adopted … that … | 把工艺失配、复位动作和带宽变化串成一条因果链。 |
| S6 · p8右 | As a result, the near-ideal noise-and-spur | As a result, … even under … | 用容差结束。原句指向的图只给电路和时序，仿写要给实际增益扫描位置。 |

### P5 · p8右→9左 C

从合成波形分出控制电压和谐波，经过传递函数得到两处频率衰减。

引 Fig. 12、Fig. 13，式 (12)–(14)。 〔图表页 p7、p8〕 将输入扰动写成可追踪的输出量，给后面失配对照建立无扰动起点。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p8右 | The reference spur can be analyzed | The spur can be analyzed using …, and … | 先指合成波形，再定义求和式，使推导有图可循。 |
| S2 · p8右 | Here, two key points should be noted | Here, two … | 预告下两句分别读直流和交流。 |
| S3 · p8右 | First, its DC value, scaled by the resistive | First, … sets … | 读直流量时保留电阻网络的比例系数。 |
| S4 · p8右 | Second, VPD(t) toggles between VDD and 2VDD | Second, … toggles …, forming … | 从电平切换推到倍频与占空比。 |
| S5 · p8右 | Its amplitude at 2 fREF is given | Its amplitude at … is given by … | 锁定频率后只列需要的谱线幅度。 |
| S6 · p8右 | To quantify the phase perturbation (φPD-to-OUT) | To quantify …, …, where … | 引入传递函数，把前面的局部幅度映射到输出相位。 |
| S7 · p9左 | By using the parameters adopted in the circuit | By using …, … shows … at … and … | 以实际参数仿真，给两个频点的衰减，后文可分别调用。 |

### P6 · p9左 C

把相位扰动写成输出谱边带，用标称条件算出杂散，并在同一频偏与瞬态仿真核对。

引 Fig. 14(a)，式 (15)–(16)。 〔图表页 p9〕 200 MHz 处 −81.37 dBc 对 −81.01 dBc 是解析和仿真的一致性检查。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p9左 | Next, the output signal of the second-stage | Next, the output … is given by … | 从干扰量转回输出信号，展开边带并解释符号。 |
| S2 · p9左 | According to (15), the reference spur | According to (15), … at … | 从一般表达式抽取 200 MHz 的目标项。 |
| S3 · p9左 | In our design, VDD is 0.8 | In our design, … is … | 用极短句固定代入的供电条件。 |
| S4 · p9左 | From (16), the calculated S REF | From (16), …, as confirmed by … | 把同一频点的解析值与瞬态仿真并列。两数相差 0.36 dB。 |

### P7 · p9左→9右 C

先公布两类非理想项，再只改变电阻，追踪哪个边沿移动、在哪个频率出现新扰动。

承 Fig. 12，式 (17)。 〔图表页 p7〕 分开写电阻和时间误差，避免两因混在同一条曲线中。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p9左 | Furthermore, the impact of resistor mismatch | Furthermore, the impact of … and … | 先列两类误差，预告下文拆开检验。 |
| S2 · p9左 | In our design, the resistor mismatch | In our design, … modulates … | 从两个边沿受扰解释为何在 400 MHz 出现扰动。 |
| S3 · p9左 | Quantitatively, the resulting edge shift of CKFrac | Quantitatively, … is given by … | 将窄脉冲的直观描述压成含相对阻值误差的公式。 |

### P8 · p9右 C

预测失配与杂散幅度的关系，给两个失配点的计算和仿真，再用 Monte Carlo 分布说明常见偏差。

引 Fig. 13、Fig. 14c/b。按论证需求先看扫描再看分布。 〔图表页 p8、p9〕 仿真与解析的趋势和绝对差分别报告，均值不能替代极端值。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p9右 | Accordingly, the resistor mismatch-related reference spur | Accordingly, … is expected to scale … | 先用预期语气提出线性关系，注意线性量是幅度。 |
| S2 · p9右 | Based on (16)–(17) and the simulated | Based on …, … are calculated …, which … | 以同两档失配配对计算与仿真。趋势相近，绝对值各差约 4.3 和 5.0 dB。 |
| S3 · p9右 | In addition, the Monte Carlo simulation | In addition, … reveals … | 再引入随机失配分布，报告均值，单独评估对总性能的影响。 |

### P9 · p9右 C

换辅助相位的时延偏差，说明频率及占空比关系。

承 Fig. 12，式 (18)。 〔图表页 p7〕 保留与电阻失配不同的频率，形成第二个可检验预测。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p9右 | Finally, given that the timing offset | Finally, given that …, … is given by … | 一整段用一个带公式的长句。换到辅助相位时延后，重新说明占空比和 200 MHz 频点。 |

### P10 · p9右 C

给时延分布，合并系统偏差与随机偏差，算最坏条件下的增量，再对照主相位。

引 Fig. 15(a/b)。 〔图表页 p9〕 区分均值、标准差与设计取值。正文时延均值 21.4 ps，图注为 21.5 ps，最坏值用 20 ps 原理图偏差起算。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p9右 | From the Monte Carlo simulation of ∆t | From …, the mean … and … | 从 Fig. 15(a) 同时读均值和标准差，二者角色不同。 |
| S2 · p9右 | To account for both random and systematic | To account for both … and …, … | 交代系统偏差和随机项怎样相加。起点用原理图的 20 ps。 |
| S3 · p9右 | According to (16) and (18), this worst | According to …, … yields … from … to … | 先报最坏扰动的增量，再用括号给起止值，落到图 b。 |
| S4 · p9右 | Similarly, a timing offset in Main | Similarly, … in Main Phase … | 切换到主支路的偏差，重新标出频率和可抑制它的滤波环节。 |

### P11 · p9右→10左 D

由参考杂散换到小数杂散，用实际相位范围截取鉴相器非线性，再看频偏与工艺角的扫描。

引 Fig. 8(a)、Fig. 16a–c。 〔图表页 p5、p10〕 在实际使用窗口内报告上界，不能扩大到全输入范围。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p9右 | Apart from the reference spur performance | Apart from …, … is mainly determined by … | 由参考杂散过渡到小数杂散，先更换主导变量。 |
| S2 · p9右 | To evaluate its impact, we | To evaluate …, first, based on … | 给出时序范围的文献依据，让后面的局部扫描有理由。 |
| S3 · p10左 | In our design, fVCO is about | In our design, …, resulting in …, as shown … | 把实际频率换成相位窗口，再到窗口内读非线性和各工艺角杂散上界。仿写可拆成两句。 |
| S4 · p10左 | As the technology node scales down | As … scales …, … | 用工艺缩放趋势收束，标明来自文献的推断。 |

### P12 · p10左→10右 E

指出二级主导噪声，给新旧谐振路径、单频差值与全调谐范围内的差值，再交代调谐实现。

引 Fig. 17a–c。a 画结构，b 比 7.6 GHz 点，c 覆盖 6.8–7.6 GHz。 〔图表页 p10〕 以仅有二次共模谐振的电路作基线，单点约 0.5 dB 与范围内 0.5–0.6 dB 都为仿真。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p10左 | For the second-stage LC-VCO design, Fig. 17(a) | For …, Fig. 17(a) depicts … | 换模块时先指向子图 a 的设计。 |
| S2 · p10左 | Aiming for a low-PN and low-power | Aiming for …, … is implemented … | 先说相噪与功耗的双重目标，再交代拓扑。 |
| S3 · p10左 | Considering that its dominant noise originates | Considering that …, we propose … | 把主导噪声源放在从句中，主句给对应的结构修改。 |
| S4 · p10左 | This design maintains a high impedance | This design maintains … while providing … | 并列二次和四次谐波阻抗，读者能分辨保留项和新增项。 |
| S5 · p10左 | This creates an AC-short condition at the source | This creates …, cancelling … | 从端口阻抗推到噪声去向，回指图 a 下方的路径。 |
| S6 · p10左 | As demonstrated by the hb+hbnoise simulation | As demonstrated by …, … translates to … | 明确仿真类型，用单点 0.5 dB 接住前句机理。 |
| S7 · p10左 | To verify the effectiveness across the entire | To verify … across …, we further evaluated … | 用目的从句切到全范围，固定 10 MHz 频偏，扫描载频。 |
| S8 · p10右 | From the results summarized in Fig. 17(c) | From …, … improves … throughout … | 报 0.5–0.6 dB 区间，把结论限制在已扫范围。 |
| S9 · p10右 | Additionally, we adopted a single-turn main | Additionally, we adopted … to … | 补支持调谐范围的器件选择，回到可实现性。 |

### P13 · p10右 E

补可调电容、偏置电流与无源滤波，说明实现代价。

承 Fig. 17a，参 Fig. 12。 〔图表页 p10、p7〕 局部无源环节的功耗不能替代整机开销。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p10右 | Moreover, a 6-bit switched-capacitor array (C2) | Moreover, … is used to adjust … | 延续上段的可调设计，说明电容阵列控制哪一处谐振。 |
| S2 · p10右 | To further minimize the overall power | To further minimize …, … and … | 并列偏置与无源环路滤波，零功耗只修饰该无源环节。 |

### P14 · p10右→11左 F

把一级与整机相噪并列，读各来源贡献，再核对关闭和开启抵消的总谱，最后说明残余主导源。

引 Figs. 18、19。另参第五节 Fig. 24 核实芯片数据。 〔图表页 p11、p12〕 Fig. 19 为 8 GHz 仿真，图内抖动 598 与 103 fs。芯片数据另有工作点，不能把一组仿真值与另一组实测值交叉相除。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p10右 | Figs. 18 and 19 present the simulated | Figs. 18 and 19 present …, along with … | 首次引两张图就交代各自工作频率、参考频率与分项构成。 |
| S2 · p10右 | The results in Fig. 18 indicate | The results … indicate …, mainly due to … | 先读一级谁主导，再用低偏置解释它为何突出。 |
| S3 · p10右 | Despite this high PN, the proposed | Despite …, …, as corroborated by … | 承认一级噪声高，回引前节工艺角仿真解释抵消条件。 |
| S4 · p11左 | Meanwhile, compared with the control case | Compared with the control …, … while … | 写清控制组关闭什么，再把小项与主要剩余来源分开。0.4% 对应噪声贡献。 |
| S5 · p11左 | When the P-OSNSC path is activated | When … is activated, … below … | 以开启状态、残余谱密度上界和作用范围收尾，衔接后面的芯片实测。 |


## R17　MWSCAS · 2026　低温宽带放大器

[IV. Experimental Results and Discussion](<../assets/library.html#open/A 1.08 mW 0.1 MHz-2.5 GHz Wideband Cryogenic SiGe LNA With 1.54-6 K Noise Temperature for SNSPD Readout.pdf>)

第三节末段谈输出匹配和减小振铃。第四节先在射频端检查增益、匹配、噪声与功耗，再接真实探测器，通过脉冲边沿、恢复和基线漂移回答前面的设计问题。

### P1 · p3左 A

说明两级放大器的工艺、核心面积、低温台和室温信号调理位置。

引 Fig. 4，读芯片、封装和测试系统，区分低温与室温部分。 〔图表页 p3〕 0.304 mm² 是核心占地。测试路径决定后面的噪声校正应说明什么。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | The two-stage cryo-LNA was fabricated using the Global- | The LNA was fabricated using … | 直接交代样片与工艺，完成由设计到实测的切换。 |
| S2 · p3左 | As shown in Fig. 4, the die | As shown …, the core area is … | 面积带两边长与面积值，应用只解释为何关心面积。 |
| S3 · p3左 | After chip tape-out, temperature-dependent measurements were | After tape-out, measurements were performed … where … | 用 where 区分受温控的冷端和室温接线。 |

### P2 · p3右→4左 A

室温测量与仿真起步，固定室温偏置降温观察增益，再在 4 K 重调偏置，依次报匹配、功耗、噪温、压缩点和文献比较。

引 Fig. 5、Fig. 6、Fig. 7、Fig. 8a/b、Table I。按偏置条件拆开前后两组，频率扫描与单点最小值分开。 〔图表页 p3、p4〕 固定偏置时 2 GHz 增益达 31.5 dB 且带宽变窄。重调后正文提及 5 GHz 的增益，图注和表格按 2.5 GHz 核带内指标。功耗也有更低的前作。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | Fig. 5 shows both the simulated | Fig. 5 shows both … | 先设室温起点，给测量和仿真的共同坐标。 |
| S2 · p3右 | It is seen that the measured | Measured …, and both … remain … | 增益与两端匹配分开报，让目标频段有明确判据。 |
| S3 · p3右 | As the cryostat is cooled down | As … cools, gain at … reaches … | 固定 2 GHz 后只改变温度，给 4 K 端点。 |
| S4 · p3右 | Here, we need to point out | This result is obtained under … | 把固定室温偏置的条件紧贴高增益，括号补带宽牺牲。 |
| S5 · p3右 | Alternatively, to evaluate the circuit performance | To evaluate …, a correction was performed … | 转入重新评估，点明校正目的和 ±1 K 的不确定度。 |
| S6 · p3右 | After optimization of the bias point | After optimization …, … | 重新声明 4 K 偏置。单独写 best 信息少，仿写宜并入下一句。 |
| S7 · p3右 | As highlighted in Fig. 7, under | Under …, the circuit maintains … | 固定功耗再写增益与匹配。正文提及 5 GHz，图注与表按 2.5 GHz 描述目标带宽，需分别核定义。 |
| S8 · p3右 | More importantly, Fig. 8(a) displays the noise | Fig. 8(a) displays …, and … | 先报全带噪温上界，再给 2 GHz 处最小值。最低点不代替整个区间。 |
| S9 · p3右 | Furthermore, to evaluate the linearity of the cryo- | To evaluate …, … was measured | 从噪声切换到线性，用目的句给出新指标。 |
| S10 · p3右 | As depicted in Fig. 8(b), at 4 | At 4 K, … achieves … | 分清输入和输出参考的压缩点，两个负 dBm 数值不互换。 |
| S11 · p3右 | As summarized in Table I, our | As summarized …, … in terms of … | 转到文献横比。表中有功耗更低的工作，评价应同时保留频带与噪温。 |
| S12 · p4左 | To quantitively evaluate the overall performance | To quantify …, a FoM is defined … | 给综合评价的分子、分母和定义。仿写时让读者在判断排序前看到公式和单位。 |

### P3 · p4左→4右 B

把样片接到 SNSPD，解释触发前和恢复后的输入输出基线。

引 Fig. 9a/b。实物连接与同一事件的时间轴配读。 〔图表页 p4〕 这里 baseline 是零偏电平，目的是判断漂移和恢复。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | To further validate the end-to-end readout | To further validate …, … was integrated … | 更换验证载体，从独立放大器进入真实读出链。 |
| S2 · p4左 | The measured temporal voltage trace represents | The measured trace represents … | 明说一条轨迹对应一次事件，再指定触发前的观察窗口。 |
| S3 · p4右 | As illustrated in Fig. 9(b), the amplified | OUT and IN remain … before … and after … | 在事件两侧核对零偏位置，将波形观察转为稳定性判断。 |

### P4 · p4右 B

从 t = 0 的事件读峰值比，再检查上升沿、恢复形态、过冲与锁定。

承 Fig. 9b。把输入与输出按同一时刻比较。 〔图表页 p4〕 0.5 至 7.2 mV 支持约 23.17 dB 的瞬态电压增益。单次脉冲不能直接给出最大计数率。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | When the SNSPD absorbs a photon | When … at t = 0, … is amplified … | 把事件起点、原脉冲与输出放在一起，给可复算的电压增益。 |
| S2 · p4右 | Specifically, the amplified waveform accurately preserves | The waveform preserves … | 由峰值转向边沿和指数恢复形态。 |
| S3 · p4右 | The output signal successfully returns to the baseline | The output returns … without … | 原句报约 0.1 μs 内恢复，图轴至 0.06 μs。分开引用正文陈述和图内可见的回落。 |


## R22　TCAS-II · 2024　MRAM 动态偏置

[IV. 1MB MRAM Simulation](<../assets/library.html#open/A Read Margin Enhancement Circuit With Dynamic Bias Optimization for MRAM.pdf>)

第三节说明反馈怎样追踪最优偏压。第四节把同一模块放进存储宏，分别问能否收敛、能否跟踪、是否降低误码和代价多大。节标题按版面写作 1MB，容量按正文与表格的 1 Mb 读。

### P1 · p3左→3右

从反馈电路进入 64 块存储宏，按共享参考、启动、周期更新和稳态占空比写实际部署。

引 Fig. 6。先看块级位置，再看与参考列和感放的关系。 〔图表页 p3〕 把扩展成本写到结构中，说明哪些资源能复用。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3左 | Following the aforementioned read margin optimization | Following …, a macro … was designed … | 借上节方法进入实尺寸宏，句尾引总图。 |
| S2 · p3右 | The macro is organized with 64 | The macro is organized … each … | 从块数展开到数据列和参考列。 |
| S3 · p3右 | Row and column drivers are placed | Drivers are placed … | 交代周围模块与选通信号。 |
| S4 · p3右 | To track the block level VOPT | To track …, a module is embedded … | 跟踪对象是块级差异，安装位置与此对应。 |
| S5 · p3右 | It is also seen from Fig. 6 | DBOs share … to save … | 用共享动作解释面积控制，实数由下一段给出。 |
| S6 · p3右 | During initialization or exit from sleep | During initialization …, … | 先写上电和唤醒目标。 |
| S7 · p3右 | After stabilization, the DBOs periodically monitor | After stabilization, … | 换到稳态，写监测漂移后如何改变偏置。 |
| S8 · p3右 | Besides, each DBO unit is activated | Each unit is activated … | 给 1/64 占空比作为降低开销的依据。 |

### P2 · p3右→4左

交代 28 nm PDK、宏与单块面积，再追溯 MTJ 模型和温度参数来源。

引 Fig. 7、Table I。版图和占比说明面积，表与文献 [13]、[15] 说明输入依据。 〔图表页 p4〕 面积占比 3.9% 与相对无模块设计的面积增幅分母不同。测量来自模型输入，本文宏结果是模拟。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | The performance of the DBO-embedded 1Mb | Performance was evaluated using … | 把后续结果限定在 28 nm PDK 的评估环境。 |
| S2 · p3右 | Fig. 7 presents the layout of the 1Mb | Fig. 7 presents … | 先指宏、模块和面积分解的位置。 |
| S3 · p4左 | A single DBO layout occupies 208.8 | A single …, and the total … | 分开给单块绝对值与全部模块占比，分母是完整宏。 |
| S4 · p4左 | Meanwhile, a physical MTJ device model | A model … was used to capture … | 声明材料参数来自已报道测量，避免把来源写成本次实测。 |
| S5 · p4左 | In addition, we also included the temperature-dependent | We also included … | 另给温度相关输入及引文，交代高温仿真依据。 |

### P3 · p4左

给采样频率和两种步长，沿粗调、翻向、稳定三阶段解释输出偏置波形。

引 Fig. 8，重点 8c，配 a/b 的控制和检测节点。 〔图表页 p4〕 用 2 μs、10 周期、目标附近的误差带与稳态纹波定义收敛，避免只说“很快”。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | Fig. 8 presents the post-layout simulation | Fig. 8 presents … | 首句明确室温、版图后仿真和观测对象。 |
| S2 · p4左 | During the simulation, the sampling rate | During …, … are … respectively | 采样率后按粗、细顺序给步长。 |
| S3 · p4左 | It can be clearly observed from Fig. 8(c) | The curve slews … under … | 先看启动阶段的上升速度。 |
| S4 · p4左 | Afterwards, the control logics promptly responds | Whenever … crosses …, … | 用条件从句把越过最优点和控制脉冲配在一起。 |
| S5 · p4左 | Eventually, the system successfully converges to (100%±2%)VOPT | The system converges … within … with … | 依次给容差、时间、等价周期数和稳态纹波。 |

### P4 · p4左→4右

扫器件参数及温度工艺角，承认端点偏离，再给快速温漂时开启和关闭模块的裕量对比。

引 Fig. 9a/b、Fig. 10a/b。先将实际偏置与理想值比较，再将两条裕量曲线比较。 〔图表页 p4、p5〕 跟踪准确度高于 98% 与读裕量改善 20% 是两项不同的判断，后者才按未启用 DBO 计。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4左 | Apart from the VOPT real-time tracking | Apart from …, … were evaluated … | 单点跟踪之后扩到工艺参数和温度的变化范围。 |
| S2 · p4左 | As illustrated in Fig. 9(a), within | Within …, VREF follows … | 先给二维扫描边界，再报高于 98% 的准确度。 |
| S3 · p4右 | Likewise, our DBO also exhibits a highly-consistent | Across …, … deviates … possibly … | 交代角落和两端的偏差，用 possibly 区分现象与解释。 |
| S4 · p4右 | Besides, by introducing the temperature variation | By introducing …, … responds … and … improves … | 温漂是输入，波形证明能跟上，配对曲线才给裕量相对变化。 |
| S5 · p4右 | Consequently, the above results evince the advantage | These results … | 结论限定为对工艺和温漂的读出适应性。 |

### P5 · p4右→5左

在两种感放下分别开关 DBO，比较变异和温度对误码率的影响，再对照延时、读能量和宏面积。

引 Fig. 11、Table II。按相同感放分组看开关，再跨感放看相近误码下的成本。 〔图表页 p5〕 OCSA 误码率约降至原来的 1/40。表注为 25–125 °C 范围的最大值。开启后裕量提取电路另用 1.1 V。原文谈功耗，表列 pJ/bit，仿写保留量纲。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p4右 | Finally, Fig. 11 examines the calculated | Fig. 11 examines … with and without … | 先给开关对照和变异来源，1000 点 Monte Carlo 对应失配提取。 |
| S2 · p4右 | Additionally, the BER was simulated with both conventional | BER was simulated with both … | 再引入第二个因素，两类感放形成四组。 |
| S3 · p4右 | Strikingly, the simulation results with either | Results with either … confirm … | 先在每类感放内部看方向，再概括数量级。 |
| S4 · p5左 | From Table II, it is referred | Under the same …, … achieves comparable … | 另做跨组比较，接近的误码水平下检查速度和开销。 |
| S5 · p5左 | Furthermore, the combination of OCSA and DBO | The combination … at the expense of … | 最低误码和代价放在同一句，基线为只用 OCSA。表列 25–125 °C 的最大 BER，读能量单位为 pJ/bit。另查供电脚注。 |


## R30　CSTIC · 2023　FinFET 寄生电阻优化

[Conclusion](<../assets/library.html#open/FinFet Source-Drain Parasitic Resistance Optimization by TCAD Simulation.pdf>)

第三单元已按同漏电和交直流权衡分别扫四个变量。结论将“主导寄生来自哪里”和“综合性能选什么范围”写在一起，保留原未编号标题。

### P1 · p3右

先回顾分阻提取，指出主导项和四个变量，再用交直流判据收拢工艺窗口，末句逐一列值。

无新图。参 Figure 2 的分量，承 Figures 3–6 的两类指标。 〔图表页 p2、p3〕 第三部分 Fin width 段称变窄会增大 Rspa，结论把减小鳍宽列入降低 Rspa 的方向。Fig. 6a 的 ΔRspa 随鳍宽增加而下降，支持前一节正文。结论中的反向措辞不直接沿用。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p3右 | In this paper, the conduction integration | A method is used to extract … | 先交代可将总电阻拆开的依据，呼应第二部分。 |
| S2 · p3右 | The result indicates that Rspa accounts | The result indicates … and … can be reduced … | 从主导分量进入调参方向。鳍宽方向与上一节冲突。Fig. 6a 的 ΔRspa 随鳍宽加大而下降，与上一节文字一致。 |
| S3 · p3右 | Moreover, the effects of varying the trench | Effects … were analyzed in terms of … | 由分阻重新引入交直流两个综合判据。 |
| S4 · p3右 | The optimized device structure consists of a trench | The optimized structure consists of … | 四个变量分别给约值或范围，按物理名称配对，避免前句顺序变化造成错位。 |


## R32　TMAG · 2020　磁化翻转成像

[IV. Conclusion](<../assets/library.html#open/Imaging Magnetization Switching Induced by Spin-Orbit Torque in Perpendicularly Magnetized Ta-CoFeB Structure.pdf>)

第三节由霍尔平台与磁畴图像的差异提出多种相互作用，末句指出还需要更多器件。结论保留这种证据强度。

### P1 · p5左→5右

概括同步电学和显微观测能多辨认的过程，提出中间平台的可能来源，再给下一项验证和应用方向。

无新图。承 Fig. 3a/b 的平台与空间图像，回看 Fig. 2、Fig. 4 的场强与扫向对照。 〔图表页 p4、p3〕 优势在识别仅用单一电阻读数会遗漏的中间态。观察到的结构和推测的形成原因分开。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5左 | In conclusion, we demonstrate that the combination | The combination … will help …, provide … and quantify … | 让联合观测作主语，按理解机制、分辨空间、估计参数三个用途收束。 |
| S2 · p5左 | Furthermore, the simultaneously obtained AHE and MOKE | The simultaneous data … may stem from … | 把直接看到的平台和畴形态写在先，潜在原因用 may 引出。 |
| S3 · p5右 | The findings in this article warrant | Findings warrant further experiments … | 点名仍待澄清的是哪一项相互作用。 |
| S4 · p5右 | Our results also offer opportunities for the control | Results offer opportunities … | 以研究机会结束，保留材料范围。 |


## R33　TMAG · 2024　负隧穿磁阻

[IV. Conclusion](<../assets/library.html#open/Interfacial Resonance States-Induced Negative Tunneling Magneto-Resistance in Orthogonally Magnetized CoFeB-MgO-CoFeB.pdf>)

第三节以态密度计算解释厚势垒与负偏置下的现象。第四节压回实验可见的两个特征，再把它们组合成表征用途。

### P1 · p5右

限定材料、厚度和偏置，配对高场反常与角向图样，再把计算能量和实验电压并置，提出两类观测互补。

无新图。承 Fig. 2b/c、Fig. 3b/c 与 Fig. 4b。先查不同厚度和偏压下的数据，再看计算峰。 〔图表页 p3、p4〕 第三节讲 −600 mV 附近的转变，结论对照计算时写 Vg ≤ −800 mV。分别按原句和判据记录，不把两处合为单一阈值。

| 句序 | 原文定位 | 英语句法提示 | 这一句如何推进 |
|---|---|---|---|
| S1 · p5右 | In conclusion, our investigation delved into | The investigation … with varied … | 第一句重设对象、异常现象和被改变的两个变量。 |
| S2 · p5右 | The observations of the high magnetic | Observations … can be attributed to … | 用两个可观测特征作并列主语，后接共同机制。 |
| S3 · p5右 | Meanwhile, the consistency between our theoretical | Consistency between … and … highlights … | 理论能量和实验偏压各自给单位和边界。原文该处 −800 mV 与前文 −600 mV 须分开查。 |
| S4 · p5右 | Furthermore, our work showcases the complementary | The work showcases … complementary … | 把单一材料上的发现归纳为两种观测互补的表征用途。 |
