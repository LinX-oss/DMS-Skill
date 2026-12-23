# 首批 R01–R13 的标题精读

第二批见 [R14–R39 题目与图](extended-cases.md)，其中 R24 与 R35 补充 Chang He 署名样本。下文分组限首批。

标题按 PDF 首页转写，点击英文题目回看本机原文。R 编号、DOI 与文件摘要见 [原文索引](corpus.md)。页码从 PDF 第 1 页算起。先读 Chang He 署名的四篇，再读另外四篇 Xufeng Kou 署名末位的论文，最后看五篇合作论文。各组内的顺序按写法安排。

**怎么看这组样本。** 13 篇均有 Xufeng Kou 署名。R04、R05、R09、R12、R13 的首页明确标注其为通讯作者。R03、R08、R10 列其联系邮箱，R10 用星号标出。R01、R02、R06、R07、R11 用作合作样本。署名能确定样本关系，无法据此判定谁拟了题目。下文的“优势”指标题向读者提出的价值，比较强度由原文证据决定。

## 一　Chang He 署名的四篇，四种不同的取舍

### R12　He 等，EDL 2026　把器件目标放在最前面

[Sub-0.2 V-V<sub>TH</sub> Cryo-CMOS Technology via Halo Implantation and Metal-Gate Engineering](<../assets/library.html#open/Sub-0.2 V-VTH Cryo-CMOS Technology via Halo Implantation and Metal-Gate Engineering.pdf>)

Chang He 第一署名，与 Yue Xin 同等贡献。Xufeng Kou 为通讯作者。

**拆开读**　*Sub-0.2 V-V<sub>TH</sub>* 给出可核验的阈值上界，*Cryo-CMOS Technology* 指明交付的是器件工艺，*via* 引出 *Halo Implantation* 和 *Metal-Gate Engineering* 两项手段。原题首个 V 是电压单位，后面的 V<sub>TH</sub> 是阈值电压符号。

**优势在哪里**　把低温阈值上移这一障碍压缩成一个读者能立即判断的目标。删去开头，读者只知道操作了两项工艺。删去 via 后半句，读者知道做到了什么，却看不到为什么值得作为技术工作发表。题目同时保留这两层。

**证据怎样接住**　第 2 页 Fig. 1a–b 分别解释金属栅和 Halo 的调节路径，Fig. 2d–e 给结构和 77 K 器件结果。第 3 页 Fig. 4 作同温文献定位，Fig. 5 用同工艺线的 uLVT、RVT 进一步比较。正文对全温区写的是低于 0.3 V，拟题时要检查 0.2 V 的适用条件。RO 同频功耗降低 37% 属于 Fig. 6 的电路仿真，留给摘要能保持题目聚焦器件。

**可迁移写法**　先找到直接解除物理瓶颈的那个量，再选能解释它的关键手段。若指标强烈依赖温点或偏置，把条件写在数字附近。拟题时先问那个数字是全样本上界、典型点，还是仅某一尺寸达到。

### R10　Yuan 等，ISCAS 2026　让读者看到流程能改变什么

[Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing](<../assets/library.html#open/Generic Cryogenic VLSI Design Flow and Optimization Strategies for Energy-Efficient Computing.pdf>)

Yumeng Yuan、Chang He、Yue Xin 同等贡献，Chang He 为第二署名。Xufeng Kou 署名末位并列星号邮箱。

**拆开读**　*Generic Cryogenic VLSI Design Flow* 给出可复用流程。*and Optimization Strategies* 增加第二项贡献，*for Energy-Efficient Computing* 给两项贡献一个共同目标。

**优势在哪里**　删掉 *Optimization Strategies* 就只剩“在低温下能走完流程”。加回这两个词，读者会期待作者说明如何利用器件差异作出更省能的选择。这是方法论文最值得借鉴的一处。形容词 *Generic* 也让作者承担跨对象验证的责任。

**证据怎样接住**　第 2 页 Figs. 1–3 解释哪些输入需要重建。第 3 页 Figs. 4–5 让读者看到阈值类型、栅长、指数组合、P/N 比如何变化。Fig. 6 把单个设计展开成多种标准单元。第 4 页 Fig. 8 和表 I 再看处理器后仿。单元图里的平均 EDP 改善和处理器同频功耗的分母不同，题目选择可复用的方法，分层结果各归其位。

**可迁移写法**　若 NN 既预测响应又驱动有约束的选择，检查两件事是否各有主图。预测误差能证明前者，实际改变哪些尺寸、多少方案通过原生复核才能证明后者。两个网络名称通常无需并列。

### R09　Tang 等，JEDS 2025　把模型覆盖和工程可用性放在同一标题

[Generic Cryogenic CMOS Device Modeling and EDA-Compatible Platform for Reliable Cryogenic IC Design](<../assets/library.html#open/Generic Cryogenic CMOS Device Modeling and EDA-Compatible Platform for Reliable Cryogenic IC Design.pdf>)

Chang He 第四署名，Xufeng Kou 为通讯作者。

**拆开读**　*Generic* 修饰建模的适用范围，*EDA-Compatible* 修饰平台与已有工具的接口。*and* 连接 *Device Modeling* 与 *Platform*。*for Reliable Cryogenic IC Design* 给出设计使用者关心的目标。

**优势在哪里**　只写模型，读者会问能否放进工具。只写平台，读者会问底层模型覆盖哪些条件。原题用两个不同的限定词分别回答。*Reliable* 落在设计用途上，题目没有承诺某个可靠性提升百分比。

**证据怎样接住**　第 4–5 页 Figs. 3–6 在多个条件下对照原 BSIM4、修正模型与数据，Figs. 8–12 处理统计变化和失配。第 8 页 Figs. 14–17 换观测量并对照电路实测，第 9 页 Figs. 18–19 给 SRAM 和 ADC 的用途。温度、几何、频率、统计覆盖分别核实，统计数据的充分性集中在两个温点。

**可迁移写法**　若模型只在一个条件拟合，标题写明那个条件。若已在多个完整对象验证并进入实际 EDA 环节，可以并列模型与工具能力。要让读者在正文中分别找到“跨条件表现”和“工具实际消费了什么输出”。

### R05　Zhu 等，TCAS-II 2026　先说明设计依据，再交代宽温性能

[Cryogenic Model-Guided All-CMOS Voltage Reference and LDO for 30–298 K Operation With a 34.5 ppm/K Temperature Coefficient](<../assets/library.html#open/Cryogenic Model-Guided All-CMOS Voltage Reference and LDO for 30-298 K Operation With a 34.5 ppm-K Temperature Coefficient.pdf>)

Chang He 第二署名，Xufeng Kou 为通讯作者。

**拆开读**　*Cryogenic Model-Guided* 把模型对设计的作用放到最前。*All-CMOS Voltage Reference and LDO* 指出设计对象，*for 30–298 K Operation* 限定难度，*With a 34.5 ppm/K Temperature Coefficient* 在末尾给出量化结果。

**优势在哪里**　温区告诉读者“要在哪些条件下保持稳定”，温度系数告诉读者“实际稳定到什么程度”。模型引导说明这些设计选择如何产生。没有用一个笼统的 *high-performance* 代替两项可检验信息。

**证据怎样接住**　第 2 页 Fig. 1 给出模型校准，Figs. 2–3 定位补偿和修调支路。第 4 页 Fig. 5b 的 LDO 未修调、修调后和仿真温度系数分别为 53.84、34.51、24.44 ppm/K。标题取修调后的实测值并四舍五入。Fig. 5a 的基准源修调后为 55.58 ppm/K。新稿含两个输出时应把数字紧贴所属对象，读者才能分辨谁达到了该值。

**可迁移写法**　若题首写 *Model-Guided*，准备好指出模型实际改变的工作点、尺寸或结构。若标题以结果收尾，选择反映目标工作条件的结果，并给出必要的校准或修调条件。

### 四篇放在一起看

| 论文 | 读者先看到什么 | 题目里最有区分力的内容 | 摘要和结果段负责什么 |
|---|---|---|---|
| R12 | 跨过一个阈值 | 目标上界与两项调节手段 | 同温对照、适用尺寸、降压代价 |
| R10 | 一套流程 | 还能给出优化选择 | 选择依据、跨门验证和处理器后果 |
| R09 | 一种建模能力 | 模型能跨条件并进入 EDA | 误差、统计范围、接口和电路检验 |
| R05 | 一种设计依据 | 宽温工作和可量化稳定性 | 哪个输出、怎么修调、相对什么改善 |

四篇都没有直接写竞争方法名称或“比某方法提高 X%”。标题先让读者看见差异所在，摘要与图表再完成公平比较。这个分工适合当前用户强调的优势导向写法。
## 二　另外四篇末位署名样本，怎样给方法命名

### R13　Wang 等，EDL 2020　给新发现命名

[Temperature-Driven Gate Geometry Effects in Nanoscale Cryogenic MOSFETs](<../assets/library.html#open/Temperature-Driven Gate Geometry Effects in Nanoscale Cryogenic MOSFETs.pdf>)

**拆开读**　*Temperature-Driven* 给变化来源，*Gate Geometry Effects* 是要解释的现象，*in Nanoscale Cryogenic MOSFETs* 框定尺度与对象。

**优势与对照**　题目把温度和几何放在一起，让读者预期降温后不同尺寸的器件会出现有规律的分化。第 2 页 Fig. 2 按极性和电学量分组，Fig. 3 拆宽度与长度的作用。第 3 页 Fig. 4 再对照原始和修正 BSIM 的转移曲线。标题把最有辨识度的物理关系前置，将 40 nm 节点和建模细节留在正文。

**迁移**　同样写低温 MOSFET，R12 问“怎样把阈值调到目标”，R13 问“什么因素改变了器件行为”。若主图最有价值的是一个反直觉的偏置依赖或几何分化，把关系写进题名。因果方向证据有限时用 *dependence on*。

### R04　Tang 等，JEDS 2022　把新增的建模维度放进主干

[Cryogenic CMOS RF Device Modeling for Scalable Quantum Computer Design](<../assets/library.html#open/Cryogenic CMOS RF Device Modeling for Scalable Quantum Computer Design.pdf>)

**拆开读**　*Cryogenic CMOS* 限定平台，*RF* 是区别于常见直流表征的关键，*Device Modeling* 是贡献，*for Scalable Quantum Computer Design* 指应用需求。

**优势与对照**　去掉 RF 会丢失整篇的验证难度。第 3 页 Fig. 4 分开本征和寄生，第 4–5 页 Figs. 6–8 提取并核验 RC，第 6–7 页 Figs. 9–11 用截止频率、S 参数幅值与 Smith 图检验。*Scalable* 修饰应用目标，文中验证层级止于器件 RF 模型。

**迁移**　动态模型工作若优势是对历史、瞬态或频响的额外描述，先把具体维度写进模型名称，再问哪项观测能区分它与静态方法。

### R08　Wang 等，EDTM 2021　把落地障碍改写成正向能力

[Designing EDA-Compatible Cryogenic CMOS Platform for Quantum Computing Applications](<../assets/library.html#open/Designing EDA-Compatible Cryogenic CMOS Platform for Quantum Computing Applications.pdf>)

**拆开读**　*Designing* 表明工作是搭建平台。*EDA-Compatible* 提到对象之前，*Cryogenic CMOS Platform* 是产物，*for Quantum Computing Applications* 给出使用方向。

**优势与对照**　已有设计环境难以覆盖所需温区。第 3 页 Figs. 1–4 先给器件和无源量，Figs. 5–8 再给存储和放大器应用。兼容性需要由模型能在哪条工具路径中使用来回答。

**迁移**　与 R09 对读。两篇都写 *EDA-Compatible*，R09 还把 *Generic … Device Modeling* 单列为贡献。新稿若已经有可验证的模型接口，标题可突出兼容性。若只生成中间数据，先点名具体产物。

### R03　Hu 等，ISCAS 2022　把模型与一个具体电路连起来

[Cryo-CMOS Model-Enabled 8-Bit Current Steering DAC Design for Quantum Computing](<../assets/library.html#open/Cryo-CMOS Model-Enabled 8-Bit Current Steering DAC Design for Quantum Computing.pdf>)

**拆开读**　*Cryo-CMOS Model-Enabled* 交代何种能力使设计成为可能，*8-Bit Current Steering DAC Design* 落实位数、架构和对象，*for Quantum Computing* 定义用途。

**优势与对照**　8 位说明任务规格，最有辨识度的是低温模型怎样支撑这套设计。第 2 页 Figs. 2–3 给器件与环振依据，Figs. 4–5 给架构和电流参考，后续 Figs. 7–11 检查参考电流和 DAC 仿真性能。具体应用比“模型可用于电路”更有说服力。

**迁移**　*Enabled* 的对象是新获得的能力，*Guided* 的对象是受模型影响的选择。二者可有交集。写题前说清去掉这条模型信息，究竟哪一步会缺依据。

## 三　五篇合作论文，哪些数字值得进标题

### R01　Zheng 等，ISOCC 2024　每比特能量和测试功能

[A 28-nm 10.4-fJ/b Cryogenic embedded DRAM with 3T1C Gain Cell and MBIST at 4-Kelvin](<../assets/library.html#open/A 28-nm 10.4-fJ-b Cryogenic embedded DRAM with 3T1C Gain Cell and MBIST at 4-Kelvin.pdf>)

**拆开读**　工艺节点 → 每比特能量 → 存储器 → 单元结构与内建测试 → 工作温点。28 nm 用于定位，3T1C 用于解释，10.4 fJ/b 直接指向低温存储的能耗约束。

**优势与对照**　第 1–2 页 Figs. 1–2 解释结构，Fig. 3 与表 I 展示功耗和比较。10.4 fJ/b 是表中读写平均项。读写单项的标签在表与正文间有出入，独立引用前需要复核。迁移到建库工作时，写明是每弧、每单元还是每套库的成本。

### R02　Qi 等，CICC 2025　把相互制约的指标同时写出来

[A PMOS-Based Deep Cryogenic CMOS Temperature Sensor Achieving a Range from 10K to 410K with a Relative Inaccuracy of 0.5% (3σ)](<../assets/library.html#open/A PMOS-Based Deep Cryogenic CMOS Temperature Sensor Achieving a Range from 10K to 410K with a Relative Inaccuracy of 0.5- -3--.pdf>)

**拆开读**　*PMOS-Based* 点出感测对象，*Achieving* 同时引出从 10 K 到 410 K 的范围与 0.5% 的相对不准确度，括号中的 3σ 给出统计口径。

**优势与对照**　只有量程，读者不知道是否够准。只有误差，读者不知道在哪个温区有效。第 2 页 Fig. 4 展示 32 颗芯片和校准处理，Figs. 5–6 将最低温度和相对不准确度一起比较。迁移时选“相同精度下的覆盖”或“相同预算下的通过率”，两项须落在同一实验条件下。

### R06　Wang 等，JSSC 2026　用可调范围定义功能

[CTH-CAM: A Cryogenic eDRAM-Based CAM With 1–26 Tunable Hamming Distance](<../assets/library.html#open/CTH-CAM A Cryogenic eDRAM-Based CAM With 1--26 Tunable Hamming Distance.pdf>)

**拆开读**　*CTH-CAM* 给名称，*Cryogenic eDRAM-Based CAM* 给实现路线，*With 1–26 Tunable Hamming Distance* 给用户可调的能力。

**优势与对照**　读者最关心的功能比内部电路名更靠近题尾。第 11 页 Figs. 16–18 给检测性能与工作条件，第 12 页表 III 与比较段说明字长。用 128 位字长的范围与 64 位字长的工作并列时，同时看归一化容限。迁移时，候选数量搭配通过规则和样本规模，避免以规模代替性能。

### R07　Ning 等，JSSC 2026　用密度兑现面积效率

[CTLIM: A 1.92 Mb/mm² 4T1C eDRAM Macro for Area-Efficient Cryogenic Ternary Logic-in-Memory](<../assets/library.html#open/CTLIM A 1.92 Mb-mm2 4T1C eDRAM Macro for Area-Efficient Cryogenic Ternary Logic-in-Memory.pdf>)

**拆开读**　*CTLIM* 给名称，*1.92 Mb/mm²* 给宏密度，*4T1C eDRAM Macro* 指出实现层次，*for Area-Efficient Cryogenic Ternary Logic-in-Memory* 点名目标。

**优势与对照**　*Area-Efficient* 在同一标题里就有可核查的密度指标。第 9 页 Fig. 12 与面积段解释宏级面积，表 VI 与讨论段交代不同编码的比较。评价的是含外围的宏密度。迁移时若写“高效”，先说清按样本、存储、时间还是能耗衡量，并确认分母包含哪些开销。

### R11　Gao 等，ICTA 2023　用工作区间识别电路

[INVITED PAPER: A 4.5-5.4GHz Digital Bang-Bang PLL for Cryogenic Applications](<../assets/library.html#open/INVITED PAPER A 4.5-5.4GHz Digital Bang-Bang PLL for Cryogenic Applications.pdf>)

**拆开读**　*INVITED PAPER* 是出版标记。4.5-5.4GHz 描述频段，*Digital Bang-Bang PLL* 描述架构，*for Cryogenic Applications* 交代场景。

**优势与对照**　频段用于判断对象是否适合任务。相噪、抖动和功耗才承担性能竞争。第 3–4 页 Figs. 8–11 区分振荡器与整环结果，第 4 页表 II 给 77 K 的频段和指标。迁移时先区分“模型运行在什么条件”和“它在哪个方面比基线好”。不沿用受邀标记。

---

下一步按 [拟题规则](titles.md) 把最有区分力的词压进题目，把完整对照交给关键图。
