# 长文从第五部分写到结论之间　JSSC 三篇逐段对读

[第五部分与结论](section-five.md) · [期刊原段与后续结论](section-five-journals.md) · [本地目录中选“长文第六、七节”](<../assets/library.html#open/课题组论文分类.html>) · [首尾索引](section-five-endings.md)

三篇在第五节之后还有技术正文。按原文缩进读 R06 的 16 ＋ 18 段、R07 的 11 ＋ 18 段、R16 的 17 段，共 80 段。另四篇在第五部分之后直接进入结论或总结，具体位置见首尾索引。正文页与图页按本机 PDF 编号。英文段首供回原文定位，段内分析和每节末的英文均为教学写法。引、承、参分别指明引、承接和建议配读。A、B 等是原文小节。

## R06　低温可调距离 CAM · Wang · JSSC 2026

[CTH-CAM: A Cryogenic eDRAM-Based CAM With 1–26 Tunable Hamming Distance](<../assets/library.html#open/CTH-CAM A Cryogenic eDRAM-Based CAM With 1--26 Tunable Hamming Distance.pdf>)

### VI. Implementation of Cryogenic ACAM Search and LIM Operation

参考电压怎样变成可用的搜索判决？从 26 个失配的最窄间隔回到感放，再用二值、三值与存内运算验证同一套硬件的用途。

| 段与位置 | 英文段首 | 段落与前后句 | 配图与读数 | 优势与边界 |
|---|---|---|---|---|
| VI-1 · p7左 | In this section, we first introduce | 导语用 first 和 Then 排好次序。第五节已给出电压间隔，本节先交代谁来判，再解释判完能做哪些操作。 | 不另配图。承 Fig. 6b，参 Fig. 7a。 〔图表页 p6、p7〕 | 上一节交付的是差分电压，这一节要交付数字结果。首句完成换层。 |
| VI-2 · p7左 | Fig. 7(a) shows the schematic of | A 从采样、保持写到使能。先点出普通强臂感放在低输入电压下失效，再只解释新增 P9、P10 的作用。 | 引 Fig. 7a。先查 N3/N4，再找并行的 pMOS 通路。 〔图表页 p7〕 | 差分足够也会因绝对电平过低而失效。设计理由给下一段明确的对照条件。 |
| VI-3 · p7左 | To quantitatively compare the FSSA with | To quantitatively compare 点出直接对手。固定 77 K、20 个失配和一万次蒙特卡洛，先写预期的逻辑 1，再报告输出。 | 引 Fig. 7b。黑色为原感放，红色为新感放，图注给 1011 MHz。 〔图表页 p7〕 | 这是同输入条件下改变感放的仿真比较。写本轮未观察到错误，保留样本数。 |
| VI-4 · p7左→7右 | To further evaluate the reliability of | 把失配加到 26。先写 13 mV 的相邻级间距，再写上升变慢的原因，最后报这一状态的读出结果。 | 引 Fig. 8。看输出到达高电平的时间及波形的离散程度。 〔图表页 p7〕 | 这里单独测新方案的边界，不能由这一组波形推得两方案的误码率比。 |
| VI-5 · p7右 | Table II summarizes all signal configurations | B 先将两种操作、两个方向放进总表，再举数据映射的例子，解释为什么要允许换方向。 | 引 Table II。把同一根线在四种配置下的作用横着读。 〔图表页 p7〕 | 可重用的数据通路是优势。字线可切换的示意不能直接给出应用耗时节省。 |
| VI-6 · p7右 | 1) Column-Wise ABCAM Operation: During the | 先写列搜索的预充状态，再给匹配时输入与存储相等的两种组合。 | 引 Fig. 9。先看 2 × 2 子阵列里保持原电位的一列。 〔图表页 p8〕 | 先把“没有变化”定义为匹配，下一段才能用变化判断失配。 |
| VI-7 · p7右→8左 | In contrast, when a mismatch occurs | In contrast 只改变匹配条件。沿充放电路径说明电位朝哪端走，最后由路径数引到容限。 | 承 Fig. 9。红、蓝箭头各追到对应线。 〔图表页 p8〕 | 由一个失配推到多个失配，再回接第五节的参考电压。 |
| VI-8 · p8左 | 2) Row-Wise ABCAM Operation: Despite the | 改成行搜索，先点名哪两组线交换职责，再以与上一图相同的次序交代预充、输入和并行比较。 | 引 Fig. 10。参 Fig. 9。子阵列尺寸不变，读信号角色。 〔图表页 p8〕 | 两幅图保持同一画法，读者能直接找到新功能来自哪里。 |
| VI-9 · p8左→8右 | When a match occurs | When 与 In contrast 成对复述判据。最后沿用前一方向的容限设定。 | 承 Fig. 10。对照匹配行和失配行的输出。 〔图表页 p8〕 | 重复写判据可以说明它在换方向后仍成立，电路背景无需再讲。 |
| VI-10 · p8右 | 3) ATCAM Operation: Unlike ABCAM, ATCAM | 换到三值搜索，先定义 X，再给相邻两个单元的三种编码。 | 参 Fig. 11a。先定位三块底色与成对单元。 〔图表页 p8〕 | 说明新增状态需要什么资源。编码容量与单个存储单元面积分开写。 |
| VI-11 · p8右 | The operational principles of ATCAM are | 从与二值相同的原理切入，紧跟着限定真正参与判断的两条线，再解释为什么另两条线即使翻转也不影响 X。 | 引 Fig. 11a。沿 NML0 和 PML1 到输出与门。 〔图表页 p8〕 | 用容易误判的特例说明电路为何能支持通配，避免只列功能名。 |
| VI-12 · p8右→9左 | Fig. 11(a) shows an example in | 用 011 对 01X 演算一次。依次处理查 0、查 1，随后用真值表推广到其余组合。 | 引 Fig. 11a/b。先追颜色再核对表中的箭头和横线。 〔图表页 p8〕 | 实例便于理解，真值表检验规则。两者都不衡量物理读出裕量。 |
| VI-13 · p9左 | For row-wise ATCAM operations, the functionalities | 用一句话换到行三值操作，指明可交换的字线与匹配线。 | 无直接图号。承 Fig. 11，参 Table II 的行列对照。 〔图表页 p8、p7〕 | 前面已讲过换向，复用条件明确即可，不必再画一组相同示意。 |
| VI-14 · p9左 | LIM refers to performing logic operations | C 以一句定义存内逻辑，下一句将它落在现有宏单元上。 | 无直接图号。参 Table II 的 LIM 两列。 〔图表页 p7〕 | 从检索切到计算时先交代复用对象，再给实现细节。 |
| VI-15 · p9左 | Fig. 12(a) shows the operational principle | 先写两条线的初态和被选两行，再用存储 1 演示放电，补出不放电的唯一条件。 | 引 Fig. 12a。蓝色支路与 NML 相接。 〔图表页 p9〕 | 由“任意一个为 1”导出 OR 及其反相输出，读者可自己验证逻辑。 |
| VI-16 · p9右 | Similarly, AND and NAND logic operations | Similarly 换到充电。将“有一个 0”与“两个都是 1”并列，再用四行数据收齐两类逻辑。 | 引 Fig. 12a/b。红色支路和下方真值表配对。 〔图表页 p9〕 | 至此说明同一硬件能做什么，第七节转向实现代价和芯片能做到的范围。 |

**自拟英文**　At 77 K and 20 mismatches, the conventional latch failed to resolve the low input voltages. The proposed sense amplifier produced the expected output in all 10,000 Monte Carlo trials under the same conditions.

**落句理由**　先固定失配数，再换电路。把 26 个失配的边界测试放在下一句，单独报告。

### VII. Measurement Results

将功能转成三个可核验的问题。保持要多长，双向读出花多少能量，九片都能达到的距离上限是多少？最后用归一化指标回到标题。

| 段与位置 | 英文段首 | 段落与前后句 | 配图与读数 | 优势与边界 |
|---|---|---|---|---|
| VII-1 · p9右 | In this section, we first introduce | 导语先列装置与常规指标，再单独留下跨芯片距离容限，最后才是文献比较。 | 无图。参 Figs. 13、16–18 与 Table III。 〔图表页 p9、p11、p12〕 | 从篇幅分配看，标题中的可调容限值得独立验证。 |
| VII-2 · p9右→10左 | Fig. 13(a) shows the cryogenic measurement | A 由测试环境写到 77 K 稳定条件，再按 FPGA、板卡、真空腔、测试芯片的信号方向介绍接口。 | 引 Fig. 13a。辨认室温端与冷端的连线。 〔图表页 p9〕 | 这些路径为后文讨论高频不确定性提供背景。 |
| VII-3 · p10左 | Fig. 13(b) presents a die photograph | 先给阵列尺寸和容量，再把后仿上限、实测上限和测试功耗放在三个有条件的句子里。 | 引 Fig. 13b。放大频率行下两条脚注。 〔图表页 p9〕 | 1011 MHz 是后仿，100 MHz 是受接口与片上时钟条件限制的实测。4.5 mW 属于后者。 |
| VII-4 · p10左 | 1) Area Breakdown: Fig. 14(a) provides | B 先给总面积，再拆阵列和外围，最后列三类外围各占整宏的比例。 | 引 Fig. 14a。读大扇区和三个小块的分母。 〔图表页 p10〕 | 63.2% 与 36.8% 合为整体。感放占总面积 12.8%，给后续能量分布一个参照。 |
| VII-5 · p10左 | 2) Data Retention Time | 定义能正确搜索的保持时长。先解释为何固定 HD 为 9，再给双温最小值及刷新周期。 | 引 Fig. 14b。0.9 V、100 MHz 下两条纵轴分别用 μs 和 ms。 〔图表页 p10〕 | 139 μs 到 98 ms 约 705 倍。先对齐单位。温度比较共用 HD 9，不能换成 77 K 才能达到的 HD 26。 |
| VII-6 · p10左→10右 | 3) Energy Consumption | 按模块交代搜索能量。先分配任务，再点出占比最大的一项，最后解释双向搜索为什么需要它。 | 引 Fig. 15a。参 Fig. 14a 的面积。 〔图表页 p10〕 | 感放用掉 43.6% 的搜索能量。写出可双向检索所需的额外感放。 |
| VII-7 · p10右 | To further investigate the energy consumption | 把能量分布换成电压扫描，按相同测试频率报告两温曲线的高端。 | 引 Fig. 15b。沿 0.9 V 对读 300 K 与 77 K。 〔图表页 p10〕 | 1.43 与 1.37 fJ/bit 属二值搜索。下一段的存内运算另有分母和活动路径。 |
| VII-8 · p10右 | Similarly, the energy breakdown and energy | 沿用相同顺序讲存内运算。先报端点降幅，再讨论为什么低电压下两温差距缩小。 | 引 Fig. 15c/d。对照 a/b，看横轴相同而纵轴量级不同。 〔图表页 p10〕 | 47.3 到 44.16 fJ/bit 约降 6.6%。把受益最大的区间带进结果句。 |
| VII-9 · p10右→11左 | The HD tolerance of the CTH-CAM | C 先定义灵敏度、精确率和 F1，再给公式。 | 无图。式 (2)–(3) 为 Figs. 16–18 的读图规则。 〔图表页 p11〕 | 先说明漏判和误报分别如何进入统计。 |
| VII-10 · p11左 | Here, true positives (TPs) are defined | Here 把 TP、FN 解释成距离阈值下的阵列事件。 | 无图。承式 (2)，参 Fig. 16a。 〔图表页 p11〕 | 在实验前明确正例如何定义。阈值处是否计入需按实际实现说明。 |
| VII-11 · p11左 | For each target HD, search words | 先构造精确失配数，再限定重复搜索的观察窗，最后给全对判据与有错时的处理。 | 无直接图号。参 Fig. 16a。 〔图表页 p11〕 | 一次正确、固定窗全对、九片全对是三种不同强度的陈述。 |
| VII-12 · p11左 | Fig. 16(a) shows the sensitivity obtained | 先给九片在 300 K 的汇总曲线，再解释为何用最差芯片界定灵敏度为 100% 的上限。 | 引 Fig. 16a。0.9 V、100 MHz，灰色单片与红色均值同画。 〔图表页 p11〕 | 共同上限为 9。均线不能替代最差样本判据。 |
| VII-13 · p11左 | Fig. 16(b) shows the receiver operating | 切到 HD 10 画 ROC，并给九片平均 F1。 | 引 Fig. 16b。读 FPR 轴和标注的工作点。 〔图表页 p11〕 | 96.2% 属 HD 10 的平均 F1，与上一段 HD 9 的全对条件各自成立。 |
| VII-14 · p11左→11右 | To further investigate the sensitivity characteristics | 固定 77 K 与 100 MHz 后扫描供电。先报全对界限，再挑 HD 18 比判别能力，末句回到级间电压不足。 | 引 Fig. 17a/b。左看各曲线离开平台的位置，右看同一 HD 的 F1。 〔图表页 p11〕 | 0.9 到 0.7 V 时容限从 26 降到 17。F1 从 98.6% 到 85.7% 则对应固定 HD 18。 |
| VII-15 · p11右 | In addition to varying temperature and | 再把供电固定，单独改频率。先写 HD 26 平台，再解释更高失配数处的变化和测量环境的可能影响。 | 引 Fig. 18a/b。实测 25–100 MHz，右图改用 HD 27。 〔图表页 p11〕 | 将可重复读数与 We believe 引出的解释分开。后仿可辅助讨论，仍需实验才能归因。 |
| VII-16 · p12左 | Table III presents a comparison of | D 先报表内参照组。用各项工作实际覆盖的温度范围界定第一项差别。 | 引 Table III。先读温度、工艺与 Silicon-Proven 行。 〔图表页 p12〕 | 77–300 K 的功能覆盖有依据。不同工艺与供电下的横表用来定位工作。 |
| VII-17 · p12左 | The CTH-CAM macro offers the widest | 先比容限上限，再除以字长，最后另列单元面积。两种参照分别在文中点名。 | 承 Table III。将 Word Length、HD Tolerance 和 Bitcell Area 分行读取。 〔图表页 p12〕 | 对 [14]，26/12 约 2.17 倍，归一后 26/128 与 12/64 相差 1.56 个百分点。结论换用 [20] 的 8/64，需交代换了对照。 |
| VII-18 · p12左 | In addition, the CTH-CAM macro introduces | In addition 最后补功能组合。先讲双向搜索，再收回同一个宏单元上复用的多种任务。 | 承 Table III 的 Function 和 Search Mode，参 Figs. 9–12。 〔图表页 p12、p8、p9〕 | 结论可保留功能和归一化容限。表中也有更低能耗的方案，避免把优势扩大到所有指标。 |

**自拟英文**　At 77 K, 0.9 V, and 100 MHz, all nine chips met the sensitivity criterion through 26 mismatches in a 128-bit word. The corresponding fraction was 20.3%, compared with 18.8% for the 64-bit design in [14].

**落句理由**　第一句是同一批芯片实测。第二句只给表内位置。[14] 为异工艺、异温且未经硅验证的参照，不从这组数分解温度收益。

## R07　低温三值存内计算 · Ning · JSSC 2026

[CTLIM: A 1.92 Mb/mm² 4T1C eDRAM Macro for Area-Efficient Cryogenic Ternary Logic-in-Memory](<../assets/library.html#open/CTLIM A 1.92 Mb-mm2 4T1C eDRAM Macro for Area-Efficient Cryogenic Ternary Logic-in-Memory.pdf>)

### VI. Comprehensive Implementation for Ternary Logic in Memory

读操作已给出两位输出。先复用原有读序列，再统一双操作数的两次判决。图示讲同一输入的四种动作，总表补齐输入空间。

| 段与位置 | 英文段首 | 段落与前后句 | 配图与读数 | 优势与边界 |
|---|---|---|---|---|
| VI-1 · p7左→7右 | This section introduces seven representative implementations | 开头按操作数将七个逻辑实现分成两组。先读单操作数，再看需要两次判决的双操作数。 | 参 Table IV、Fig. 9。原文第二个 NTI 有上划线。 〔图表页 p6、p7〕 | 先给分类依据，读者才知道下面哪些差异来自参考设置，哪些来自新增步骤。 |
| VI-2 · p7右 | One-operand operations reuse the read operation | A 明确沿用 V-B 的读出时序，只列发生变化的参考电压和输出选择。 | 无直接图号。承 Fig. 8，参 Table IV。 〔图表页 p6〕 | 最短的跨节衔接可以只说“沿用什么、改变什么”。 |
| VI-3 · p7右 | For the STI, the output corresponds | 用一个逻辑定义引出 STI。先说明参考配置与普通读相同，最后点出用了另一对输出。 | 参 Table IV 的 Read 和 STI 行。 〔图表页 p6〕 | 参考参数相同，输出端改变。把创新落在具体改动处。 |
| VI-4 · p7右→8左 | For NTI and N̅T̅I̅ operations | 换到 NTI 及其互补运算。先写需要分辨的两个状态，接着给位线电平、参考值和互补输出。 | 引 Table IV。看 Np 从 16 到 10 以及两行的反相符号。 〔图表页 p6〕 | 给出约 510 mV 的参考值及选择理由。转换为文本时保留互补符号。 |
| VI-5 · p8左 | For two-operand ternary LIM operations, two | B 指出两个操作数在同一列，随后一次引出四个实例。 | 引 Fig. 9a–d。输入统一为 +1 和 0，输出码在各图底部。 〔图表页 p7〕 | 固定输入让读者直接看出哪条通路改变。单个输入组合的覆盖留给总表。 |
| VI-6 · p8左 | All two-operand ternary LIM operations follow | 先用 All 写共同的两步，再讲短接位线、选通路径和两次采样分别产生哪一位。 | 承 Fig. 9，参 Fig. 7 的 TG0 和感放。 〔图表页 p7、p6〕 | 四个例子共有的动作只写一次。两个步骤对应同一输出码的两位。 |
| VI-7 · p8左 | For the MAX operation, Step 1 | For the MAX 先给两步路径，再逐步写连接、电压、参考。 | 承 Fig. 9a。与 Table V 的 +1、0 行交叉看。 〔图表页 p7、p9〕 | 两步都用 NMOS。550 和 0 mV 落在不同的判决步骤，输出为 10。 |
| VI-8 · p8左 | For the MIN operation, Step 1 | MIN 复用相同句法，换成 PMOS 路径及相反连接次序。 | 承 Fig. 9b。保持预充与拉高分别标明。 〔图表页 p7〕 | 前后两段的语序相同，读者只需找变化的器件、节点和结果。 |
| VI-9 · p8左→8右 | For the CONS operation, Step 1 | CONS 沿用两步格式，第一步放电，第二步由另一类器件充电。 | 承 Fig. 9c，参 Table V。 〔图表页 p7、p9〕 | 相同输入下与 MIN 都输出 11。相同结果可以来自不同实现。 |
| VI-10 · p8右 | For the ANY operation, Step 1 | ANY 同样切换器件。第一步上拉，第二步维持预充电位。 | 承 Fig. 9d，参 Table V。 〔图表页 p7、p9〕 | 输出 10 与 MAX 相同。用不同输入的真值行判断两种运算有何不同。 |
| VI-11 · p8右 | Table V summarizes the RBL voltages | 一句话将四个实例推到所有输入组合，同时交代后仿、模型及其温压。 | 引 Table V。看 3 × 3 组输入和每个操作的两个电压、两位结果。 〔图表页 p9〕 | 77 K、0.9 V 的后仿表用于检验逻辑。芯片能耗和保持能力要到下一节才有实测。 |

**自拟英文**　Each two-operand operation uses the same two sensing steps. Selecting the conduction path in each step implements MAX, MIN, CONS, or ANY without changing the sensing sequence.

**落句理由**　主语先给共性，再用动作指明差别。表格列明不同参考配置，避免把时序相同写成全部参数相同。

### VII. Experimental Results

把全阵列最差保持、后仿频率、实测能量与文献密度分开验证。结论优先选择有明确分母且扣题的一组优势。

| 段与位置 | 英文段首 | 段落与前后句 | 配图与读数 | 优势与边界 |
|---|---|---|---|---|
| VII-1 · p8右 | This section presents the test setup | 按测试装置、保持、频率、能量与横向比较预告本节。 | 不另配图。参 Figs. 10–15 与 Table VI。 〔图表页 p8、p9、p10、p11〕 | 功能已讲清，下一问是这些功能的代价。末尾另有一小节讨论二值替代方案。 |
| VII-2 · p8右 | Fig. 10 shows the cryogenic test | A 按信号从 FPGA 到芯片的方向交代搭建与降温。 | 引 Fig. 10。跟踪控制信号和测试数据，辨认接头位置。 〔图表页 p8〕 | 装置为后面的直接测量范围提供依据。 |
| VII-3 · p8右 | This work implements a test chip | 换成芯片作主语。先给 28 nm 和 128 × 128，再给存储规模、标称电压与温区。 | 引 Fig. 11a/b。核对照片和性能表。 〔图表页 p8〕 | 容量先用 trit 写。后续换成等效 bit 时说明换算。 |
| VII-4 · p8右→9左 | Fig. 12 shows the area breakdown | 从芯片面积分到阵列和外围，再列主要外围，最后计算整个宏的密度。 | 引 Fig. 12。用 0.0135 mm² 作面积分母，含外围。 〔图表页 p9〕 | 128 × 128 × 1.58 bit 除以宏面积约为 1.92 Mb/mm²。先说明每个三值单元折算 1.58 bit。 |
| VII-5 · p9左 | Unlike conventional SRAM, the stored data | B 先用 SRAM 作背景，说明为什么 eDRAM 必须刷新。再将泄漏和电容分别对应到低温与结构。 | 无直接图号。参 Fig. 13 的实际保持分布。 〔图表页 p9〕 | 引文和仿真解释趋势。没有单独去掉电容的对照，无法给它分配具体增益。 |
| VII-6 · p9左→9右 | In this work, data retention time | 定义保持时间后，先选最短的 +1 状态，再让全阵列写入该状态。随后报告分布、最小值和双温变化。 | 引 Fig. 13a/b。直方图看左尾，双纵轴先换算成同一单位。 〔图表页 p9〕 | 平均 33 ms、最大 54 ms，刷新取最小 18 ms。相对 300 K 的 56 μs 约为 321 倍。 |
| VII-7 · p9右→10左 | Fig. 14 shows the post-layout simulated | C 首句直接标明最高频率来自后仿。接着给接口与时钟条件，说明为何选用重校准模型。 | 引 Fig. 14。两个面板均写 Simulated。 〔图表页 p10〕 | 测试限制与估计方式先于结果出现。后面引用峰值时仍应保留来源。 |
| VII-8 · p10左 | At 300 K and 0.9 V | 温度变化前后按同一顺序列四类操作，再说平均趋势。末尾将增强和限制作用分别写出。 | 引 Fig. 14a/b。固定 0.9 V 逐条对齐图例。 〔图表页 p10〕 | 1.47 GHz 对应 STI，0.41 GHz 对应 ANY。文中 11.3% 是跨电压统计，不能由单个端点代替。 |
| VII-9 · p10左 | As the supply voltage decreases, the | 先说降压使绝对频率降低，再写低温下的相对改善随电压如何变。由强弱传输通路解释操作间差异。 | 承 Fig. 14。看 STI 低压点及另外两类曲线缺失的点。 〔图表页 p10〕 | 0.70–0.75 V 下部分操作可能失效。新图标出原因，缺失点不得填零或连线外推。 |
| VII-10 · p10左→10右 | Fig. 15 shows the measured LIM | D 由后仿频率切到 100 MHz 下的实测能量。固定操作顺序和电压，逐列换温，再解释电压依赖。 | 引 Fig. 15a/b。按同操作、同供电配对两幅柱图。 〔图表页 p11〕 | 例如 STI 在 0.9 V 从 27.63 降至 23.63 fJ/bit，约降 14.5%。各操作分开核算。 |
| VII-11 · p10右 | Fig. 15(c) shows the energy breakdown | 以 ANY 为例，先将六个模块对到动作，再指出两个主要耗能环节。 | 引 Fig. 15c。77 K、0.9 V、100 MHz。 〔图表页 p11〕 | 感放占 47%，参考电压电路占 28%。这一分解对应 ANY，不能直接当作七类操作的均值。 |
| VII-12 · p10右 | Table VI presents the comparison with | E 把对手按三值存储、低温存储和存内逻辑分组。先写自己能覆盖的温区与保持条件。 | 引 Table VI。先核温区、供电和数据类型。参 Fig. 13。 〔图表页 p11、p9〕 | 文献表回答工作位置。18 ms 应回 Fig. 13 确认为最小保持时间。 |
| VII-13 · p10右 | The CTLIM macro employs a 4T1C | 用单元面积引出宏密度。将 1.92 分别与 1.58、1.63 对照。 | 承 Table VI 的 Macro Density 行。 〔图表页 p11〕 | 对 [4] 和 [15] 的分母不同。正文报 1.21 倍和 1.18 倍，按显示值重算约为 1.215 和 1.178 倍。 |
| VII-14 · p10右 | In terms of functionality, previous works | 换到功能维度。先列已有布尔操作，再写本工作的单、双操作数三值逻辑。 | 承 Table VI 的 Data Type、LIM Type 与 LIM Function，参 Table IV。 〔图表页 p11、p6〕 | 能存三值与能直接做三值运算分别占一行。功能优势可以脱离速度排名独立陈述。 |
| VII-15 · p10右→11左 | In addition, the proposed macro achieves | 先报最高频率并解释来源，再给多种运算的实测能量范围。 | 承 Table VI 的 †，回看 Fig. 14 与 Fig. 15。 〔图表页 p11、p10〕 | 1.47 GHz 为后仿。23.63–31.27 fJ/bit 为 100 MHz 下的实测。两个条件不能拼成同一个工作点。 |
| VII-16 · p11左 | Although the CTLIM offers a higher | F 将高密度放到适用负载，再写外围面积、保持和二值兼容性的代价。 | 无直接图号。参 Figs. 12–13。 〔图表页 p9〕 | 改作二值预计延长 12%，保留 estimated。估计与三值全阵列的直接测量分句。 |
| VII-17 · p11左→11右 | To further evaluate the efficiency of | 用具体加法器检验逻辑效率。先匹配可表示的数值范围，再分别数位数和逻辑操作数，最后列出各项变化。 | 本段用内嵌算式。参 Fig. 9 识别操作类型，Fig. 15 读每次能耗。 〔图表页 p7、p11〕 | 11 位至 7 trit，99 次至 71 次，操作数降 28.3%。能量降 29.6% 是原文报告，复算还需二值基准及活动条件。 |
| VII-18 · p11右 | These results indicate the potential of | These results 接回加法器，再把潜在任务扩展到计算密集型应用。 | 不新增图。承上段的操作计数。 | 加法器例子支持可行方向。下一节回到已核实的密度、保持和功能，未将推理任务列为芯片基准。 |

**自拟英文**　At 77 K and 0.9 V, the measured minimum retention time across the array was 18 ms. At the same temperature and supply voltage, the measured energy ranged from 23.63 to 31.27 fJ/bit across the five operations tested at 100 MHz.

**落句理由**　分别点出阵列最差值和五种操作的范围。频率上限若有必要保留，用 post-layout simulations 作下一句的主语。

## R16　4–410 K 温度传感器 · Sha · JSSC 2026

[A 0.45% Relative Inaccuracy (3σ) PMOS Threshold Voltage-Based Cryo-CMOS Temperature Sensor Operating From 4 to 410 K](<../assets/library.html#open/A 0.45- Relative Inaccuracy -3-- PMOS Threshold Voltage-Based Cryo-CMOS Temperature Sensor Operating From 4 to 410 K.pdf>)

### VI. Measurement Results

第五节给出三温噪声预算。第六节不仅要对照预测，还要说明测量对象、校准步骤、模型没有覆盖的温点与前作做得更好的指标。

| 段与位置 | 英文段首 | 段落与前后句 | 配图与读数 | 优势与边界 |
|---|---|---|---|---|
| VI-1 · p8右 | Fig. 9 shows the die micrograph | 第五节已估算噪声，第六节先从芯片照片切到验证对象。用面积与白框说明哪些晶体管、电容属于被测功能。 | 引 Fig. 9。核对照片和版图中的白框。 〔图表页 p9〕 | 同框还含其他测试管，面积归属要按所报传感器口径。 |
| VI-2 · p9左→9右 | Fig. 10 shows the measurement setup | 从装置到热路径，再走到参考温度计。用主导热阻与自热估计回应读者对低温误差的疑问。 | 引 Fig. 10a–c。参照正反面追踪热连接与信号线。 〔图表页 p9〕 | 约 53 mK 是估算的自热误差。比较对象是测温不准度，不能拿它替代分辨率。 |
| VI-3 · p9右 | To minimize bias- and reference-voltage-induced measurement | To minimize 接回上节最主要的偏置与参考噪声。交代具体电源与板级滤波。 | 承 Fig. 10，回看 Table I。 〔图表页 p9、p8〕 | 用分析结果解释测试选择。没有开关滤波器的对照，不单报其降噪比例。 |
| VI-4 · p9右 | Twenty sensors from different dies were | 以样本数起句，把 4–300 K 与 310–410 K 的装置和稳温措施分开。 | 无直接图号。承 Fig. 10，参 Fig. 12 的温区。 〔图表页 p9、p10〕 | 20 颗来自不同裸片。分段说明如何测到全温范围，避免让人以为所有温点用同一套温箱。 |
| VI-5 · p9右 | To verify the functionality of the | 先验证转换电路。固定一端，扫另一端，再把三种偏置码对电压差的线性响应与式 (11) 对照。 | 引 Fig. 11。只看 4 K 同一横轴上的三条曲线。 〔图表页 p9〕 | 这里检验低温能否完成电流、时间和数字转换，下一问才是温度响应是否线性。 |
| VI-6 · p9右→10左 | Fig. 12 shows the measured N+ | A 先交代 20 颗的三个原始读数，并说明两个随温量叠加产生的非线性。 | 引 Fig. 12。先看 4–410 K 的原始码。 〔图表页 p10〕 | 把原始量留作同数据下的参照，读者可以判断变换解决了什么。 |
| VI-7 · p10左 | Fig. 13 shows the measured NOUT | 将主语换成处理后的输出。先解释片间差异，再分断点上下两侧读趋势，最后回扣式 (12)。 | 引 Fig. 13a/b。全温与 4–55 K 局部用相同输出量。 〔图表页 p10〕 | 局部图揭示低温的剩余弯曲，直接给下一段分段校准的依据。 |
| VI-8 · p10左→10右 | Since the NOUT-T exhibits a breakpoint | Since 承接约 55 K 的断点。两段分别以 4、300 K 校偏，再据 20 条残差的共同趋势去除系统非线性。 | 引 Fig. 14a/b。注意两幅纵轴量程不同。 〔图表页 p10〕 | +1/−0.8 K（3σ）在两段固定系数五阶校正之后取得。对照图若改量程，正文要给绝对值。 |
| VI-9 · p10右→11左 | Fig. 15 shows the measured temperature | B 先定义恒温连续读数的标准差及平均方法，再把 0.8 ms 下的三个实测值与上一节同温预测逐一配对。 | 引 Fig. 15 与 Table I。沿相同时间截面读 240、300、400 K。 〔图表页 p10、p8〕 | 计算值分别低于实测值 15.9%、13.1%、15.7%，以实测为分母。4 K 有测量，预算表没有此点。 |
| VI-10 · p11左 | At short conversion times (<10 ms) | 将短、长转换时间分开解释。先用白噪声平均的斜率，再讲低频噪声平台，最后给四温同一时间截面。 | 承 Fig. 15。看斜率改变的位置和 30 ms 处的纵坐标。 〔图表页 p10〕 | 4 K、30 ms 对应 42.6 mK。该值在结论再现，复用时补回时间条件。 |
| VI-11 · p11左→11右 | Fig. 16(a) shows the measured total | C 先报实测总功耗，再由读数提取振荡频率，最后说明无法分路实测的原因和仿真范围。 | 引 Fig. 16a/b 与 Fig. 17。总功耗、提取频率、模拟占比分图。 〔图表页 p11〕 | 4 K 总功耗 54 μW 来自测量。分项仿真覆盖 240–400 K，无法充当 4 K 的逐模块读数。 |
| VI-12 · p11右→12左 | Fig. 18 shows the measured supply | D 按模拟和数字两路供电分述。每一路先说服务的模块，再解释降压时什么先失效。 | 引 Fig. 18a/b。按温度核对各自可运行的最低端点。 〔图表页 p11〕 | 4 K 下 AVDD 的限制与 DVDD 的限制不同。将最低供电写成有对应支路和温度的量。 |
| VI-13 · p12左→12右 | Fig. 19 shows the measured NOUT | E 先给六温分布，再指出约 80 K 以下离散度增速变快。以 may 提出器件解释，接着折回等效阈值。 | 引 Fig. 19a–f。读各面板的标准差、均值及比值，参式 (12)。 〔图表页 p12〕 | 400、80、4 K 的相对离散度依次为 0.20%、0.36%、0.65%。等效阈值由输出反推。 |
| VI-14 · p12右 | To further verify the contribution of | To further verify 引出独立的器件参数仿真。先写一千次蒙特卡洛，再限定三个 PDK 支持的温点。 | 引 Fig. 20。看 240、300、400 K 的横轴与单位。 〔图表页 p12〕 | 仿真计划单起一段，提醒读者验证覆盖面比测量窄。 |
| VI-15 · p12右 | The simulated results are shown below | 逐温并列模拟和反推的标准差。先判断支持范围内是否接近，随后用这条关系解释更低温的散布。 | 承 Fig. 20，回看 Fig. 19。 〔图表页 p12〕 | 对应三点分别约 1.535、1.534、1.532 mV 与 1.68、1.64、1.62 mV。4 K 原因仍属推测。 |
| VI-16 · p12右→13左 | Table II summarizes the performance of | F 分两次挑选最有意义的对手。先对 [20] 写宽温与精度取舍，再对 [23] 写标准 CMOS 工艺与低温分辨率的取舍。 | 引 Table II。联读温区、工艺、样本数、误差统计、转换时间和脚注。 〔图表页 p13〕 | [20] 的 p-p 和本文的 3σ 不可直接相除。保留对方的优势，最后才据可能的限制提出降噪方向。 |
| VI-17 · p13左→13右 | A comparison of the proposed sensor | 对照表之后只画出支撑题名的两项关系。两幅图横轴相同，纵轴分别改为相对不准度和工作温跨度。 | 引 Fig. 21a/b。定位左侧的红星和参照组，再回查 Table II。 〔图表页 p13〕 | 最低温度与温跨度共同界定用途。结论保留跨温验证，另给低温分辨率，不宣称每一项都领先。 |

**自拟英文**　At a conversion time of 0.8 ms, the noise model underestimated the measured standard deviation by 13.1%–15.9% at 240, 300, and 400 K. At 4 K, the measured resolution reached 42.6 mK with a conversion time of 30 ms.

**落句理由**　先在模型支持的三点报告偏差方向和分母，再把 4 K 的结果作为独立测量。不能由总噪声相近证明每个噪声源都算对了。
