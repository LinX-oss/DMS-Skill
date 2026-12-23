# 重点图精读　从看图顺序到英文句子

[逐图索引](figure-index.md) · [面板设计](figure-planning.md) · [原图与选段](<../assets/library.html#R12-F5/课题组论文逐图对读.html>)

先看图，遮住分析写下读到的差别与条件。再查图注有没有给全比较条件，最后看正文在哪一句改用另一种参照或给出量化。标作“原注短语”和“正文短语”的英文来自原件，其余成段英文为自拟教学改写，有时补入原注未明说的比较条件。正文中的 Fig. 编号属于范文。用于新稿时重写对象、数值、图号与图源。

## Chang He 署名样本

<a id="r12-f5"></a>

### R12 EDL 图 5　先消去一种解释，再回到使用条件

[低阈值工艺全篇图序](figure-atlas/R12.md) · [看原图与正文](<../assets/library.html#R12-F5/课题组论文逐图对读.html>) · [与 R12-F6 并看](<../assets/library.html#R12-F5~R12-F6/课题组论文逐图对读.html>)

先看 b，同过驱动能回答优势是否仅由阈值平移带来。再看 d，同供电才对应电路能调用的电流。a 交代为何需要换横坐标，c 保留最小尺寸的完整曲线。

**原注短语**　p3　*(Experimental) Comparisons of*  
**正文短语**　p3 左栏 y751　*As illustrated in Fig. 5a*

图注第一词划定实测证据，第二词才是比较。正文把 a 前置来引入器件名称，到 b 则把图号放在与两种基线的差额之后。用同一图做两件事，先认对象，再读数。

**图注改写**

> Measured threshold voltage and saturation current for the three process options. (a) Threshold voltage and (b) current at matched overdrive versus channel length. (c) Current versus overdrive at 77 K. (d) Current at supply voltages of 0.6 and 0.9 V.

**正文改写**

> A lower threshold alone could raise the current at a given gate voltage. At matched overdrive, the Cryo-CMOS devices still deliver a higher saturation current than the uLVT controls [Fig. 5(b)]. Figure 5(d) then compares the available drive at the two supply voltages.

**句子怎样接**　先把替代解释写成一句可检验的预测。第二句把控制量放在前面，主语落到器件，动词写观察。末句换到应用条件，为图 6 的同频比较铺路。不要把两个偏置下的增益相加。

<a id="r12-f6"></a>

### R12 EDL 图 6　先认定可达，再谈节省

[低阈值工艺全篇图序](figure-atlas/R12.md) · [看原图与正文](<../assets/library.html#R12-F6/课题组论文逐图对读.html>) · [与 R10-F8 并看](<../assets/library.html#R12-F6~R10-F8/课题组论文逐图对读.html>)

图 a 标出不能起振的区域和共同频率。图 b 的前两行可看降温，后两行可看同温换工艺与电压。条内数字是动态分量，条端才是总值。

**原注短语**　p3　*(Simulated) Comparisons of*  
**正文短语**　p3 右栏 y533　*In view of power consumption*

沿用图 5 的名词骨架，首词由实验换成模拟。正文读完 a 的速度，用一个短语把视线转向 b 的功耗。先比较降温，再比较同温同频下换器件和电压，两个分母彼此独立。

**图注改写**

> Simulated performance of a 215-stage ring oscillator. (a) Frequency versus temperature at two supplies. (b) Dynamic and static power at 610 MHz. The 77 K comparison uses 0.9 V for uLVT and 0.6 V for Cryo-CMOS.

**正文改写**

> At 77 K, the simulated Cryo-CMOS oscillator reaches 610 MHz at 0.6 V, whereas its uLVT counterpart requires 0.9 V [Fig. 6(a)]. At this frequency, total power falls from 4.59 to 2.94 mW despite a larger static component [Fig. 6(b)].

**句子怎样接**　先交代频率怎样配平，再报两端总数和反向变化的分量。按图上两端值复算约 35.95%，正文报 37%，原因待核。写作时先报端点，回查未舍入数据。

<a id="r35-f4"></a>

### R35 MWSCAS 图 4　让结构上改了哪里和训练表现相邻

[物理引导解耦网络提参全篇图序](figure-atlas/R35.md) · [看原图与正文](<../assets/library.html#R35-F4/课题组论文逐图对读.html>) · [与 R35-F8 并看](<../assets/library.html#R35-F4~R35-F8/课题组论文逐图对读.html>)

上、下两行对齐输入和输出，右侧各有训练曲线。读 a 的平台和 b 的分支，再核实横轴分别到 1000 和 200 轮，纵轴与误差对象也变了。

**原注短语**　p3　*Comparison of neural network architectures*  
**正文短语**　p3 左栏 y61　*fails to achieve acceptable mean absolute errors*

图注先点名比较的是网络结构。正文以旧网络为主语，先写可见的训练问题，把图号挂在问题后，下一句才归因。仿写时把已观察到的平台与待验证的原因分句。

**图注改写**

> Network configurations and training traces for parameter extraction. (a) A single network predicting all outputs. (b) Four subnetworks predicting separate parameter groups. Insets show mean absolute error over the indicated epoch ranges.

**正文改写**

> The error of the joint network levels off early in training [Fig. 4(a)]. After the outputs are grouped by device response, the four subnetworks reach low training errors within the displayed interval [Fig. 4(b)]. The next test compares device characteristics reconstructed from the extracted parameters with measurements.

**句子怎样接**　共同主语先落到误差，再把分组动作提前，下一句换到器件输出。子网指标与总误差需对齐。若要归因于解耦，补相同预处理和容量的消融。若要声明加速，补等精度端到端计时。

<a id="r35-f8"></a>

### R35 MWSCAS 图 8　将代表性预测与角点包络分开读

[物理引导解耦网络提参全篇图序](figure-atlas/R35.md) · [看原图与正文](<../assets/library.html#R35-F8/课题组论文逐图对读.html>) · [与 R35-T1 并看](<../assets/library.html#R35-F8~R35-T1/课题组论文逐图对读.html>)

从简化的 101 级电路回到同温的实测点，先比较 TT 曲线，再看快慢角。表 I 换成方法覆盖。这三种参照各支持一句不同的结论。

**原注短语**　p4　*Comparison of measured and simulated results*  
**正文短语**　p4 右栏 y92　*As depicted in Fig. 8*

图注把实测和模拟并列，随后给级数和角点。正文前置图号，以校准后的模型作主语，用 tracks 说温度走势，再给误差。下一句才介绍上下界。

**图注改写**

> Frequency of a 101-stage ring oscillator from 4.2 to 298 K. Symbols show measurements. Curves show simulations at the typical (TT), fast (FF), and slow (SS) process corners.

**正文改写**

> To test the extracted model at circuit level, we compared the oscillator frequency with the TT prediction at each temperature (Fig. 8). The measured frequencies follow the temperature trend and lie between the FF and SS curves. Table I compares task coverage and validation across extraction methods.

**句子怎样接**　第一句写验证目的和参照，第二句写可见趋势和范围，第三句转换比较维度。正文另报误差在 10% 内，若迁移为定量结论须注明参考曲线、分母和聚合方法。角点不赋予概率覆盖率。

<a id="r09-f6"></a>

### R09 JEDS 图 6　用全体误差约束代表曲线

[统计模型与 PDK全篇图序](figure-atlas/R09.md) · [看原图与正文](<../assets/library.html#R09-F6/课题组论文逐图对读.html>) · [与 R09-F19 并看](<../assets/library.html#R09-F6~R09-F19/课题组论文逐图对读.html>)

在 a 里按列固定极性，上下换几何。线性和对数电流轴分别照顾强、弱电流。b 把多组尺寸放回温度轴，检查代表例有没有漏掉高误差组。

**原注短语**　p5　*(a) Cryogenic transfer characteristics*  
**正文短语**　p4 右栏 y447　*as highlighted in Fig. 6(b)*

图注从 a 的绝对曲线开始。正文重点在 b，先给平均误差和计算定义，句末才点 b。仿写时让需要审查的统计指标靠近它的分母和样本单位。

**图注改写**

> (a) Measured and modeled transfer curves for two NMOS and PMOS geometries at a drain-bias magnitude of 0.05 V. (b) RMS error versus temperature for the indicated device dimensions.

**正文改写**

> The model follows the transfer curves for the two geometries in Fig. 6(a). To check how well these examples represent the size sweep, Fig. 6(b) reports RMS error separately for each geometry and temperature.

**句子怎样接**　第一句只承担可见曲线的一致性。第二句明确为何改用误差图。要写优于旧模型，把图 3–5 中的旧模型也带到同一组误差计算中，说明 RMS 的归一化办法。

<a id="r09-f19"></a>

### R09 JEDS 图 19　文字可以两次读同一幅波形

[统计模型与 PDK全篇图序](figure-atlas/R09.md) · [看原图与正文](<../assets/library.html#R09-F19/课题组论文逐图对读.html>) · [与 R09-F3 并看](<../assets/library.html#R09-F19~R09-F3/课题组论文逐图对读.html>)

图 a 在总架构中圈出局部，b 只画新增放电路径，c 对齐输入、时钟和两路输出。正文按 a → c → b → c 讲故障、处理和恢复。

**原注短语**　p9　*(a) Cryogenic 5-bit flash ADC*  
**正文短语**　p9 左栏 y674　*the third panel of Fig. 19c*

图注从系统到局部再到波形。正文把引用细化到 c 的第三条轨迹，让读者辨认哪一路停止切换。改动和恢复分两次引图，读者不必在四条波形里猜。

**图注改写**

> (a) Flash ADC and original preamplifier. (b) Revised discharge path. (c) Input, clock, and output waveforms for the two designs at 10 K.

**正文改写**

> At 10 K, the simulated output of the original preamplifier stops switching [Fig. 19(c)]. To restore the discharge path, the revised design adds the branch shown in Fig. 19(b). With this branch, switching resumes over the interval highlighted in Fig. 19(c).

**句子怎样接**　第一次引 c 说具体失效，第二次指向同一时间窗的恢复。原结构在正文中称为模拟。图注中 real-time 不能把两组波形都确认为芯片实测。

<a id="r10-f8"></a>

### R10 ISCAS 图 8　同一张图，垂直读节省，水平读上限

[低温 VLSI 流程全篇图序](figure-atlas/R10.md) · [看原图与正文](<../assets/library.html#R10-F8/课题组论文逐图对读.html>) · [与 R10-T1 并看](<../assets/library.html#R10-F8~R10-T1/课题组论文逐图对读.html>)

先沿 500 MHz 的竖线查功耗差，再沿横轴看可达频率延伸。横向箭头没有固定功耗。表 I 可复算并查归一化面积。

**原注短语**　p4　*Power-Frequency for optimized RISC-V processor*  
**正文短语**　p4 左栏 y373　*are compared in Fig. 8*

图注用两个量命名坐标，正文先把两种实现并列作比较对象。句末定位后转向定时分析，写最大频率。回到相同频率时重新交代供电，避免共享上一个条件。

**图注改写**

> Processor power versus frequency for the 77 K implementation and the 298 K reference. Vertical markers indicate common operating frequencies. The horizontal span marks the difference in maximum frequency.

**正文改写**

> At 500 MHz, the 77 K implementation consumes 14.38 mW, compared with 15.47 mW for the 298 K reference (Fig. 8 and Table I). Its maximum frequency extends to about 667 MHz. This second comparison uses a different operating point.

**句子怎样接**　前置频率锁住纵向读数，第二句另起上限。实现和温度都变了，结果归给整套配置。若归因于某一单元，还需要同温和同约束的替换试验。

<a id="r05-f5"></a>

### R05 TCAS-II 图 5　把校准收益和模型误差交给两张图

[低温基准源与稳压器全篇图序](figure-atlas/R05.md) · [看原图与正文](<../assets/library.html#R05-F5/课题组论文逐图对读.html>) · [与 R05-F6 并看](<../assets/library.html#R05-F5~R05-F6/课题组论文逐图对读.html>)

两行分别是参考源与稳压器，温度共用，纵轴和负载各异。每行先比实测修调前后，红三角留给预测问题。图 6 的样本是设置。

**原注短语**　p4　*Temperature-dependent output voltages*  
**正文短语**　p3 右栏 y710　*As highlighted in Fig. 5(a)*

图注总领两行曲线，再在同一顺序下列出三个状态的数值。正文先看参考电压距目标有多远，跨页谈稳压器时重新交代负载，条件不会误套给第一行。

**图注改写**

> Measured outputs before and after trimming, with simulations for comparison. (a) Voltage reference. (b) LDO at a 1 mA load. The trim point is 150 K.

**正文改写**

> Trimming reduces the measured temperature coefficient of the reference from 109.58 to 55.58 ppm/K [Fig. 5(a)]. For the LDO at 1 mA, the corresponding values are 53.84 and 34.51 ppm/K [Fig. 5(b)]. Figure 6 examines prediction errors across trim settings.

**句子怎样接**　用相同句法读两行，每次重申模块或负载。第三句换中心词到预测误差。不要把单颗芯片上的不同修调设置计为多颗独立芯片。

<a id="r24-f10"></a>

### R24 JQE 图 10　用同轴的两组曲线排查竞争解释

[跨温区光电二极管全篇图序](figure-atlas/R24.md) · [看原图与正文](<../assets/library.html#R24-F10/课题组论文逐图对读.html>) · [与 R24-F11 并看](<../assets/library.html#R24-F10~R24-F11/课题组论文逐图对读.html>)

相同偏置看温度颜色的分离，同温度看两种线型的距离。算得的 RC 限制带宽随温度变化很小，测到的总带宽并非如此。

**原注短语**　p5　*Calculated RC-limit bandwidth results*  
**正文短语**　p5 左栏 y688　*as demonstrated in Fig. 10*

图注用 Calculated 只修饰计算项。正文在偏置和温度之后落图号，短句提炼 RC 变化小，下一句转到估计渡越项。三句话对应比较、观察和下一步推断。

**图注改写**

> Measured 3-dB bandwidth and calculated RC-limited bandwidth of the 28-μm device versus bias at five temperatures. Line style distinguishes the two quantities and color denotes temperature.

**正文改写**

> The calculated RC limits nearly coincide across temperatures (Fig. 10). Under reverse bias, the measured bandwidths remain separated. This difference motivates a separate estimate of the transit-time contribution in Fig. 11.

**句子怎样接**　先说一种解释应当带来的走势，再指出哪一组观察仍未解释。最后用 estimate 引出推算。图 11 来自分解，图 12 的空间结果仍须标明模拟来源。

## 其他通讯样本

<a id="r04-f10"></a>

### R04 JEDS 图 10　让同一套参数接受四种端口检验

[射频器件建模全篇图序](figure-atlas/R04.md) · [看原图与正文](<../assets/library.html#R04-F10/课题组论文逐图对读.html>) · [与 R04-F11 并看](<../assets/library.html#R04-F10~R04-F11/课题组论文逐图对读.html>)

四格按 S₁₁、S₂₁、S₁₂、S₂₂ 排列，频率横轴相同。主图先看传输和反射幅度，下一图改变表示看复平面的轨迹。

**原注短语**　p6　*Cryogenic MOSFET RF compact model verifications*  
**正文短语**　p6 右栏 y504　*As illustrated in Fig. 10*

图注长在器件几何和固定偏置，正文的重点换成同一套参数。引图后先说明采用模型的方法，再说多种器件的一致性。随后换到复平面核验。

**图注改写**

> Measured and modeled magnitudes of (a) S₁₁, (b) S₂₁, (c) S₁₂, and (d) S₂₂ at |VGS| = |VDS| = 1.1 V. Symbols and lines distinguish measurements and predictions for the four devices.

**正文改写**

> Using the same fitted parameter set, the model follows the frequency dependence of all four magnitudes (Fig. 10). The complex-plane trajectories in Fig. 11 provide a further check on the phase response.

**句子怎样接**　整句的主角是一套模型能同时解释哪些量。幅度与相位来自相关观测，不能计为两次独立验证。面板刻度不同，跨端口排误差大小时先统一度量。

<a id="r13-f4"></a>

### R13 EDL 图 4　末图恢复首图的坐标，让旧模型露出偏差

[低温栅几何效应全篇图序](figure-atlas/R13.md) · [看原图与正文](<../assets/library.html#R13-F4/课题组论文逐图对读.html>) · [与 R13-F1 并看](<../assets/library.html#R13-F4~R13-F1/课题组论文逐图对读.html>)

按列固定极性，按行更换尺寸。先认实测点，再找虚实线分离最大的偏置和温度。回看图 1，找出新加的参照。

**原注短语**　p3　*Cryogenic transistor compact model validation*  
**正文短语**　p3 右栏 y526　*as emphasized in Fig. 4*

图注只先说模型验证。正文先写温度范围和基线何时开始偏离，句末用图号支撑区别。下一句把提取参数连回前面的独立观测。

**图注改写**

> Measured and modeled transfer characteristics for NMOS and PMOS devices of two geometries. Dashed lines denote the original BSIM model and solid lines the revised model. Symbols denote measurements.

**正文改写**

> The original model departs from the measured curves as the devices cool (Fig. 4). Including the geometry dependence narrows the discrepancy for the two sizes shown. The width and length sweeps in Figs. 2 and 3 help separate the underlying trends.

**句子怎样接**　把“变准”落到同一偏置下线和点的距离。样本图只写所示尺寸。图 4 标出 300 K，图注沿用图 1 配色，前文出现 298 K，精确温点引用前应核对。

<a id="r14-f2"></a>

### R14 EDL 图 2　分布的中心、宽度和两态间隔各有用途

[底钉扎 VCMA-MRAM全篇图序](figure-atlas/R14.md) · [看原图与正文](<../assets/library.html#R14-F2/课题组论文逐图对读.html>) · [与 R14-F4 并看](<../assets/library.html#R14-F2~R14-F4/课题组论文逐图对读.html>)

a 显示 562 个器件的回线。b、c 让本工作与前作两组分布同场，d 对齐两个电阻态。双计数轴的柱高不能直接当样本比例。

**原注短语**　p2　*(a) Measured hysteresis curves of 562 devices*  
**正文短语**　p2 左栏 y656　*Fig. 2a reveals that*

样本数紧跟第一项量测，图注给每组读出偏置。正文第一次以图为主语说整体现象，后面换成统计量作主语并把 b、c、d 附到数值旁。

**图注改写**

> (a) Hysteresis loops for 562 devices at a 200 mV read voltage. (b) Stray-field distributions. (c) Tunneling magnetoresistance and (d) state resistance distributions at 100 mV, with previous results for reference.

**正文改写**

> Mean tunneling magnetoresistance rises from 105.3% in the earlier devices to 178.9% here [Fig. 2(c)], a difference of 73.6 percentage points. The separation between the two resistance distributions in Fig. 2(d) shows why this change matters for readout.

**句子怎样接**　第一句给前作、两端值与差值单位，第二句把均值移到读裕量。相对变化约 69.9%。样本、几何和测试细节有差别时保留来源，不把全部差异归给一个动作。

<a id="r15-f24"></a>

### R15 JSSC 图 24　开关同一路径，最后才积分

[免校准级联锁相环全篇图序](figure-atlas/R15.md) · [看原图与正文](<../assets/library.html#R15-F24/课题组论文逐图对读.html>) · [与 R15-F25 并看](<../assets/library.html#R15-F24~R15-F25/课题组论文逐图对读.html>)

读同频偏处两条谱线的垂直差，再看带外是否趋同。查图内三行积分标记，打开与关闭两组先用相同杂散口径，再单列去杂散值。

**原注短语**　p12　*Measured PN of the P-OSNSC-based PLL*  
**正文短语**　p12 右栏 y407　*Fig. 24 compares the overall PLL*

原注短到只给对象和实测性质。正文让图作主语，用 compares 定义两种状态。后续再给带内下降、带外保持和积分时如何处理杂散。脱离上下文单独展示时把比较条件补回图注。

**图注改写**

> Measured phase noise with the cancellation path disabled and enabled. RMS jitter is integrated from 10 kHz to 100 MHz. The spur-excluded result is shown separately.

**正文改写**

> Enabling the cancellation path suppresses the in-band phase noise by about 20 dB, with little change at large offsets (Fig. 24). Over 10 kHz to 100 MHz, rms jitter including spurs decreases from 619 to 127.8 fs. Figure 25 accounts for the power used by the added circuitry.

**句子怎样接**　先报局部和未改善区，再报同口径的整体指标，最后引代价。图 7 的局部仿真不能代替图 19 的整机预测。114.7 fs 仅属开启且剔除杂散的口径。

<a id="r17-f6"></a>

### R17 MWSCAS 图 6　把未重调这一条件放进图注

[低温宽带放大器全篇图序](figure-atlas/R17.md) · [看原图与正文](<../assets/library.html#R17-F6/课题组论文逐图对读.html>) · [与 R17-F7 并看](<../assets/library.html#R17-F6~R17-F7/课题组论文逐图对读.html>)

图 6 横轴为温度，读固定偏置下 2 GHz 的增益。图 7 换成频率横轴，回答重调后的频带。两图都是实测，控制问题不同。

**原注短语**　p3　*Measured gain at 2 GHz*  
**正文短语**　p3 右栏 y480　*Here, we need to point out*

图注先锁频点，以完整句补温度范围和未重调偏置。正文将图号贴在终点值之后，紧接一句提醒固定偏置的限制。新稿可把该限制提前到报数句，减少来回核对。

**图注改写**

> Measured gain at 2 GHz from 4 to 300 K. The room-temperature bias settings are retained throughout the sweep.

**正文改写**

> With the room-temperature bias held fixed, the gain at 2 GHz increases from 22.3 dB at 300 K to 31.5 dB at 4 K (Fig. 6). The accompanying bandwidth reduction motivates a separate frequency sweep after bias adjustment (Fig. 7).

**句子怎样接**　首句同时固定偏置与频点。第二句把代价变成换工作点的理由。动态模型中也要分清冻结参数跨条件测试和每个条件重新拟合。

<a id="r22-f10"></a>

### R22 TCAS-II 图 10　沿同一条温度轨迹比较开关状态

[MRAM 动态偏置全篇图序](figure-atlas/R22.md) · [看原图与正文](<../assets/library.html#R22-F10/课题组论文逐图对读.html>) · [与 R22-F11 并看](<../assets/library.html#R22-F10~R22-F11/课题组论文逐图对读.html>)

顶行是温度，中行是输出对目标，底行才是开启和关闭。先在高温平台画一条想象的竖线，逐行读同一时刻。

**原注短语**　p5　*(a) Simulated DBO*  
**正文短语**　p4 右栏 y604　*as highlighted in Fig. 10(b)*

图注开头定为仿真，先控制响应再写裕量。正文在同一句里写温度变化率和相对改善，两处各自紧贴对应字母。读者能看出哪一项需要有无模块的对照。

**图注改写**

> Simulated response to a temperature ramp and return. (a) Temperature and regulated reference voltage relative to the target. (b) Sensing margin with dynamic bias optimization enabled and disabled.

**正文改写**

> During the simulated temperature ramp, the regulated voltage tracks the target [Fig. 10(a)]. At the high-temperature plateau, the enabled circuit retains a larger sensing margin [Fig. 10(b)]. Figure 11 tests how this margin translates into read errors.

**句子怎样接**　每换一行先重新认图例。第一句是跟踪，第二句才是对照，第三句换到任务后果。原文报约 20%，迁移到新图要给清起止时刻、分母和取值方式。

<a id="r30-f3"></a>

### R30 CSTIC 图 3　把局部单调变化和系统折中并排

[FinFET 寄生电阻优化全篇图序](figure-atlas/R30.md) · [看原图与正文](<../assets/library.html#R30-F3/课题组论文逐图对读.html>) · [与 R30-F5 并看](<../assets/library.html#R30-F3~R30-F5/课题组论文逐图对读.html>)

左图横轴直接扫沟槽深度。右图把深度改成点序，横轴换成归一化电容，纵轴在固定关断电流下比较驱动。右侧箭头负责找回扫描方向。

**原注短语**　p2　*(a) Variation of each resistance component*  
**正文短语**　p2 右栏 y348　*Figure 3(b) shows*

图注先标扫描变量，b 再写固定关断电流下的两个归一化指标。正文在解释完各分项后用 b 作新句主语，提醒读者从电阻变化转向综合选点。

**图注改写**

> Simulated effect of trench depth. (a) Change in the resistance components. (b) Normalized saturation current at fixed off-current versus normalized gate-to-drain capacitance. The arrow indicates increasing depth.

**正文改写**

> The external resistance decreases as the trench deepens [Fig. 3(a)]. The normalized drive current reaches a maximum before the end of the sweep, while capacitance continues to increase [Fig. 3(b)]. This tradeoff favors an intermediate depth.

**句子怎样接**　第二句用另一个量解释为何不能把参数推到极端。图中扫描到 59 nm，正文另见 60 nm，先查实际网格。红框表示模拟选点，不能当作已制造的工艺窗口。

<a id="r32-f3"></a>

### R32 TMAG 图 3　把曲线上的状态逐一连到显微帧

[磁化翻转成像全篇图序](figure-atlas/R32.md) · [看原图与正文](<../assets/library.html#R32-F3/课题组论文逐图对读.html>) · [与 R32-F2 并看](<../assets/library.html#R32-F3~R32-F2/课题组论文逐图对读.html>)

小场下先沿 A–C，再沿回程找平台。按字母回看显微画面中同一位置，与图 2 的较大外场结果配读。

**原注短语**　p4　*(a) Current-induced asymmetric magnetization switching*  
**正文短语**　p3 右栏 y516　*in Fig. 3(a)*

图注用完整条件界定小场下的异常。正文把 A、B、C 的路径和图号嵌在主语附近，再说明它相对大场保留了什么。换扫描方向时另标平台和对应帧。

**图注改写**

> Switching at an in-plane field of +10 mT. (a) Hall resistance along the two current sweeps. (b) Kerr images at the labeled states on the return sweep. Insets in (a) show the forward sequence.

**正文改写**

> The forward sweep retains the abrupt transition observed at +30 mT [Figs. 2 and 3(a)]. On the return sweep, an intermediate plateau appears. The corresponding images in Fig. 3(b) show coexisting domains over this interval.

**句子怎样接**　先以保留的行为建立参照，再定位异常，最后用空间观察约束解释。动态建模可让时间曲线上的事件与状态快照共用字母。图 4 复用的曲线应注明来源。

<a id="r33-f2"></a>

### R33 TMAG 图 2　在共同取值范围内比较两种厚度

[负隧穿磁阻全篇图序](figure-atlas/R33.md) · [看原图与正文](<../assets/library.html#R33-F2/课题组论文逐图对读.html>) · [与 R33-F3 并看](<../assets/library.html#R33-F2~R33-F3/课题组论文逐图对读.html>)

上排的两种势垒厚度用了不同磁场范围。先在交集内辨认共性，再沿厚膜图独有的高场部分看异常和插图，下一图换角度验证。

**原注短语**　p3　*Gate-dependent normalized TMR curves*  
**正文短语**　p2 右栏 y540　*inset of Fig. 2(a)*

原注先统一归一化曲线的量名，再分势垒厚度。正文第一次需要的是插图中的电阻趋势，精确引用到 inset。回到主图讨论磁场扫描时重新指明轴和区间。

**图注改写**

> Bias-dependent magnetoresistance for MgO barriers of (a) 2.5 and (b) 3 nm. Panels (c) and (d) summarize the resistance change and characteristic fields for the 3 nm devices.

**正文改写**

> The 3 nm devices exhibit an additional resistance change at high fields under negative bias [Fig. 2(b)–(d)]. We next examine the angular response of the same devices (Fig. 3) to test whether this component has a distinct symmetry.

**句子怎样接**　先写异常在什么样品和条件下存在，再给下一测量可检验的预期。图 a 未覆盖的区间不能据缺图判为无效应。微观计算与直接观测分别命名。

## 跨图对读　换一项条件后重写结果句

- [器件实测如何接到电路模拟 · R12-F5 / R12-F6](<../assets/library.html#R12-F5~R12-F6/课题组论文逐图对读.html>)　先看同过驱动能排除哪种解释，再看同频时要用什么供电。把证据来源和保持不变的量各换一次。
- [文献位置与同线对照 · R12-F4 / R12-F5](<../assets/library.html#R12-F4~R12-F5/课题组论文逐图对读.html>)　前图的横轴跨工艺节点，后图改成同一工艺线上的参照。写“超过谁”时先选证据更接近的那一组。
- [让末图回到首图 · R13-F1 / R13-F4](<../assets/library.html#R13-F1~R13-F4/课题组论文逐图对读.html>)　固定极性和温度编码，检查原始曲线怎样变成新旧模型的裁判。追一条冷端曲线读点线距离。
- [训练表现与任务结果 · R35-F4 / R35-F8](<../assets/library.html#R35-F4~R35-F8/课题组论文逐图对读.html>)　先问子网的训练目标是否一致，再问同一温度下预测是否接近环振实测。中间还需图 5–7 的器件验证。
- [预测吻合与能力覆盖 · R35-F8 / R35-T1](<../assets/library.html#R35-F8~R35-T1/课题组论文逐图对读.html>)　点线距离用来检验频率预测，表格说明谁做到了哪些任务。检查哪一处真的给了运行时间。
- [从个例与总体到故障恢复 · R09-F6 / R09-F19](<../assets/library.html#R09-F6~R09-F19/课题组论文逐图对读.html>)　左边查各尺寸误差，右边确认阈值变化怎样改变原电路，再读改后波形。拟合与设计动作各有证据。
- [同频功耗与频率上限 · R10-F8 / R10-T1](<../assets/library.html#R10-F8~R10-T1/课题组论文逐图对读.html>)　沿 500 MHz 竖线读两组，再对表中的功耗和面积。把 667 MHz 那一行单独用于可达性。
- [修调前后与设置分布 · R05-F5 / R05-F6](<../assets/library.html#R05-F5~R05-F6/课题组论文逐图对读.html>)　固定温度比较修调，换到右图后检查统计单位。芯片数量和配置数量分别是多少。
- [由竞争解释走到分量估计 · R24-F10 / R24-F11](<../assets/library.html#R24-F10~R24-F11/课题组论文逐图对读.html>)　先检验 RC 项能否解释总量，再看推算的渡越项。把用于反推的数据和用来独立检验的数据区分开。
- [CICC 与 JSSC 怎样分配谱图 · R19-F5 / R15-F24](<../assets/library.html#R19-F5~R15-F24/课题组论文逐图对读.html>)　在左下找到整机开关，再对右图。短稿把多项结果拼在一页，长文将级间、整机、杂散与扫频分到图 22、24、26–29，图 25 另报成本。
- [CICC 与 JSSC 怎样拆校准图 · R02-F4 / R16-F14](<../assets/library.html#R02-F4~R16-F14/课题组论文逐图对读.html>)　短稿把原读数、局部放大和两步校准放在一图，长文分给图 12–14。32 颗与 20 颗、温区和刻度各异。这里只比较组织。
- [预测与同芯片开关实测 · R15-F19 / R15-F24](<../assets/library.html#R15-F19~R15-F24/课题组论文逐图对读.html>)　把整体预测接到整体实测，核对频偏与开关状态。局部路径图 7 留给机理。
- [近似同功耗和同噪声 · R18-F2 / R18-T1](<../assets/library.html#R18-F2~R18-T1/课题组论文逐图对读.html>)　结构图定位前级，表分成两列。口头试写两句，每句只锁一种条件。
- [动态跟踪与读错概率 · R22-F10 / R22-F11](<../assets/library.html#R22-F10~R22-F11/课题组论文逐图对读.html>)　同一时刻依次读温度、偏置、裕量。第二幅换成误码，核实两种放大器的开关基线。
- [一个参照不够时 · R26-F5 / R26-T1](<../assets/library.html#R26-F5~R26-T1/课题组论文逐图对读.html>)　两种等效电感解决不同的公平问题，分别从表中找出锁定量。
- [多次扫参用同一副坐标结构 · R30-F3 / R30-F5](<../assets/library.html#R30-F3~R30-F5/课题组论文逐图对读.html>)　沿深度和侧墙厚度各走一次分量与代价。先认点序，再决定取中间值还是端点。
- [同刊的两种交叉验证 · R32-F3 / R33-F2](<../assets/library.html#R32-F3~R33-F2/课题组论文逐图对读.html>)　一篇让回线字母对应照片，一篇把厚度和偏压拆开后再测角度。决定自己的机制需要空间图还是另一种激励。
- [预测与实测场图 · R36-F12 / R36-F18](<../assets/library.html#R36-F12~R36-F18/课题组论文逐图对读.html>)　对齐位置、单位、基线次序和色标，先看高值区移动，再用图 11、17 核对效率条件。
- [扫描与困难时段 · R25-F4 / R25-F6](<../assets/library.html#R25-F4~R25-F6/课题组论文逐图对读.html>)　从扫描中选有依据的困难条件，再看时域误差。不要从一个时刻反推所有条件的平均波形质量。
- [局部收益计入驱动后还剩多少 · R39-F15 / R39-T3](<../assets/library.html#R39-F15~R39-T3/课题组论文逐图对读.html>)　分别读器件与系统效率，再查表中各列的测量边界和输入条件。
