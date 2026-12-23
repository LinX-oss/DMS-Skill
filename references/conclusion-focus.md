# 结论精读　同一项结果，长版和短版怎样选择

[结论写法](conclusion.md) · [全部 39 篇与选篇方法](conclusion-index.md) · [本机对读](<../assets/library.html#open/论文结论专项对读.html>) · [原文目录](corpus.md)

下面是 15 篇的**教学改写**。每组第一段英文为展开版，第二段为压缩版，均由原论文的正文和图表重新组织，未充当原文引句。压缩版可接在结果节后，前文需已交代对象与测试设置。直接点编号旁的入口核对原段、每句话和图表。数值只服务原例。不要移入新稿。

选样沿用语料库口径。Xufeng Kou 明列通讯或通讯邮箱 13 篇，Chang He 署名 6 篇，交集 4 篇。R12、R35 为 Chang He 一作。以下讨论文章呈现的写法，署名无法确定谁亲笔写了哪一句。

**先读一对。** R12、R35 比较如何在工艺取舍与电路核验之间选终点。R09、R04 比较平台和器件模型各能走到哪一级。R13、R24 比较两段式的两种理由。R10、R05 比较换工况与换模块。R14、R22 比较换参照与换分母。R32、R33 比较两种机理证据。R15、R17 比较整机指标与真实输入。R30 练习处理结论与原图冲突。

## R12　工艺不以最大倍数收尾

[原段与读图](<../assets/library.html#R12/论文结论专项对读.html>) · [图 5](<../assets/library.html#R12-F5/课题组论文逐图对读.html>)

**读法**　原文由 we 走向器件特征，最后把可调的阈值放到主语位置。要把优势写得更实，可以把图 5(d) 等供电的近邻对照移入中句。

> We adjusted the halo implant and gate metal to lower the threshold voltage of 28-nm CMOS devices at 77 K. At a supply voltage of 0.6 V, the modified NMOS device delivered a saturation current above 0.8 mA/μm, compared with less than 0.34 mA/μm for both the uLVT and RVT devices. The threshold setting therefore provides a way to trade leakage against drive current at low supply voltages.

> At 77 K and 0.6 V, the modified NMOS device delivered more than 0.8 mA/μm in saturation, compared with less than 0.34 mA/μm for either reference device.

**取舍**　压缩后保留同温、同供电和两个参考器件，阈值与漏电取舍要在上段已有解释。原结论选开关比，示范改选同供电驱动。环振功耗是另一层仿真，不能和器件实测共用 measured。

## R35　用环振回答提取出的模型能做什么

[原段与读图](<../assets/library.html#R35/论文结论专项对读.html>) · [表 I 与图 8](<../assets/library.html#R35-T1~R35-F8/课题组论文逐图对读.html>)

**读法**　原文五句依次换成方法、比较、温度表征、环振验证和迁移。把表 I 中真正有区别的任务组合留住，用图 8 结束，删去缺乏同口径计时的形容词。

> We used a physics-guided set of decoupled networks to extract nominal and statistical compact-model parameters from 4.2 to 298 K. The two single-temperature methods in Table I cover nominal behavior only. At the measured temperatures, the oscillation frequencies of a fabricated 101-stage ring oscillator fell between the simulated slow and fast process corners.

> The extraction flow covered nominal and statistical behavior from 4.2 to 298 K. At each tested temperature, the measured frequency of a 101-stage ring oscillator fell within the simulated process-corner range.

**取舍**　展开版第 2 句给能力对照，短版留实物检查。若正文已给标称预测误差，可另写频率误差在 10% 以内。落入角点包络不是该误差的计算方法。图 4 的轮次也不提供用时对照。

## R05　把两项输出配到自己的基准上

[原段与读图](<../assets/library.html#R05/论文结论专项对读.html>) · [图 5](<../assets/library.html#R05-F5/课题组论文逐图对读.html>)

**读法**　原文以 respectively 保持模块次序。若读者关心改动带来的收益，使用模块内前后对照，比给两组绝对输出再交叉配对更容易读。

> A cryogenic PDK guided the design of a voltage reference and a low-dropout regulator operating from 30 to 298 K. With trimming, the measured temperature coefficient fell from 109.58 to 55.58 ppm/K for the reference and from 53.84 to 34.51 ppm/K for the regulator at a 1-mA load.

> Across 30–298 K, trimming reduced the measured temperature coefficient of both circuits, to 55.58 ppm/K for the reference and 34.51 ppm/K for the regulator at 1 mA.

**取舍**　短版要求上文已给未修调数据。原文的负载调整率是后仿估计。若题眼落在负载阶跃，另起一句用 Post-layout simulations indicated 开头。

## R09　把平台优势落到一项改变的设计决定

[原段与读图](<../assets/library.html#R09/论文结论专项对读.html>) · [图 19](<../assets/library.html#R09-F19/课题组论文逐图对读.html>)

**读法**　原文从平台到证据，再到设计策略。教学改写保留一个前置放大器设计选择，避免抽象的 reliable 再说一次。

> We incorporated temperature-dependent device characteristics and mismatch statistics into a cryogenic CMOS design kit. At 10 K, circuit simulations exposed a limitation of the original preamplifier. With a revised preamplifier, the 5-bit flash ADC supported rail-to-rail operation at 500 MSa/s in the design study.

> The 10-K design study identified a preamplifier limitation and guided a revision that enabled rail-to-rail operation of the 5-bit flash ADC at 500 MSa/s.

**取舍**　原文明确把原设计失效列为仿真。改版的波形按原图和正文描述，避免扩成两颗芯片的同条件实测。若关注建模精度，另选图 3–6 的同偏置结果。

## R10　用两个句首固定两个工作点

[原段与读图](<../assets/library.html#R10/论文结论专项对读.html>) · [图 8 与表 I](<../assets/library.html#R10-F8~R10-T1/课题组论文逐图对读.html>)

**读法**　原文用 or 区分工程选择。改成两个带条件的句子，可以分别核对固定量和比较量。两个版本都应保留仿真来源。

> We used the cryogenic design flow to implement a RISC-V processor for operation at 77 K. At the same supply voltage, simulations predicted a 33% higher maximum clock frequency for the 77-K implementation than for the room-temperature reference. At 250 MHz, the predicted power was 10.8% lower.

> Relative to the room-temperature implementation, the 77-K design offered a simulated 33% increase in maximum frequency at the same supply voltage or a 10.8% reduction in power at 250 MHz.

**取舍**　同供电与同频率均留在句内。两种实现的温度和单元选择都变了。若要把收益分给单项优化，还需消融。原段末尾的资助句不纳入结论练习。

## R24　用两段分开器件结论与改版建议

[原段与读图](<../assets/library.html#R24/论文结论专项对读.html>) · [图 8 与图 10](<../assets/library.html#R24-F8~R24-F10/课题组论文逐图对读.html>)

**读法**　原文第一段到 analysis 为止，下一段沿用 analysis，把主语转到吸收层。教学版把观测、限制与建议分句。展开版用空行表示换段。

> The photodiode maintained a zero-bias bandwidth of about 4 GHz from 300 to 5 K. Under reverse bias, the temperature dependence of the RC limit alone could not account for the observed loss of bandwidth.
>
> The transport analysis points to a longer electron transit time in the absorber. Extending the intrinsic region could help preserve the electric field at low temperatures.

> Under reverse bias, the measured bandwidth loss exceeded what the change in the RC limit could explain. The analysis identifies electron transit through the absorber as a target for redesign.

**取舍**　保留反偏条件，零偏的总带宽与推算的渡越限制项不同。could 对应尚待实验的结构，不能写成新器件已经恢复带宽。

## R04　用两个观测方式支撑同一建模判断

[原段与读图](<../assets/library.html#R04/论文结论专项对读.html>) · [图 10 与图 11](<../assets/library.html#R04-F10~R04-F11/课题组论文逐图对读.html>)

**读法**　原文从表征到寄生分量，再到设计意义。改写将结尾停在验证范围，并指出另一项尚需验证的输出。

> We incorporated temperature-dependent parasitic elements and gate geometry into an RF model for cryogenic MOSFETs. The model reproduced the measured S-parameter magnitudes and the trajectories on the Smith chart for the devices examined. Extending this evaluation to noise would help assess its use in low-noise circuit design.

> The model reproduced both the measured S-parameter magnitudes and the Smith-chart trajectories across the device geometries examined.

**取舍**　幅值与复平面是互补检查。两者源于同一组端口参数，不能写成两个独立测试集。没有原模型误差时用 reproduced。

## R13　先写谁在哪些条件下失配，再核对物理量

[原段与读图](<../assets/library.html#R13/论文结论专项对读.html>) · [图 4 与图 2](<../assets/library.html#R13-F4~R13-F2/课题组论文逐图对读.html>)

**读法**　By using only one set 把限制提前。原文先指图 4 中的新旧曲线，再回图 2 检查内部量。第二段的迁移前提可以压成半句或暂缓写。

> With one parameter set, the modified BSIM model reproduced the measured transfer curves of the n- and p-channel devices from 298 to 10 K. The original model matched the room-temperature curves but missed the low-temperature trends. The modified model also captured the observed dependence of mobility and the n-factor on device geometry.

> A single parameter set captured the low-temperature trends that the original BSIM model missed across the measured device geometries.

**取舍**　短版仍有参数预算、原模型和实测范围。省去其他节点的迁移。若文章主张物理一致性，恢复第三句，比加一个应用形容词有价值。

## R14　同类结构与跨路线各有比较边界

[原段与读图](<../assets/library.html#R14/论文结论专项对读.html>) · [图 2 与图 4](<../assets/library.html#R14-F2~R14-F4/课题组论文逐图对读.html>)

**读法**　原文从前作转向横表。示范主动舍去未统一条件的路线排名，留下近邻器件和另一项耐久试验。

> The bottom-pinned junctions showed a larger read margin than the previously reported top-pinned devices. The mean TMR increased from 105.3% to 178.9%, a difference of 73.6 percentage points. Separate endurance tests demonstrated operation beyond 10¹⁴ cycles under the applied test pulses.

> The mean TMR of the bottom-pinned devices exceeded that of the reported top-pinned devices by 73.6 percentage points.

**取舍**　百分比之差写 percentage points。若写相对增幅，应为约 69.9%。separate 避免将 0.6 ns 翻转与耐久脉冲合成一次测试。

## R15　让成本与对照结果一起出现

[原段与读图](<../assets/library.html#R15/论文结论专项对读.html>) · [图 24 与图 25](<../assets/library.html#R15-F24~R15-F25/课题组论文逐图对读.html>)

**读法**　原文先讲替代了哪条路径，再讲整片。若读者已经读过机制，开关对照比重复拓扑更能说明抵消的价值。

> The PLL samples first-stage disturbances through a bypass path that requires no gain calibration. Enabling cancellation reduced the measured rms jitter from 619 to 127.8 fs over 10 kHz–100 MHz, including spurs. The fabricated PLL consumed 4.48 mW, of which the cancellation circuitry accounted for 0.53 mW.

> With cancellation enabled, rms jitter fell from 619 to 127.8 fs over 10 kHz–100 MHz including spurs, at a total PLL power of 4.48 mW.

**取舍**　开关前后用相同积分带。114.7 fs 已剔除杂散，不能替换同口径结果。0.53 mW 是分项，不能直接当开关功耗差。

## R17　用一次真实输入把频域能力接回任务

[原段与读图](<../assets/library.html#R17/论文结论专项对读.html>) · [图 7 与图 9](<../assets/library.html#R17-F7~R17-F9/课题组论文逐图对读.html>)

**读法**　原文在能耗和大信号边界之后换到 Time-domain tests。动态模型也可先说频域或全段性能，再用实测事件说明实际意义。

> At 4 K, the readout amplifier provided 19–23 dB of gain from 0.1 MHz to 2.5 GHz while consuming 1.08 mW. In a detector-pulse measurement, the peak amplitude increased from 0.5 to 7.2 mV. The output returned to baseline within about 0.1 μs with no visible overshoot.

> In the recorded detector event, the amplifier raised the pulse peak from 0.5 to 7.2 mV and returned to baseline within about 0.1 μs.

**取舍**　短版把事件和恢复留住。一次脉冲的 23.17 dB 幅度比与频带增益是两个量，也不足以推断阵列吞吐率。

## R22　将跟踪优势落到读错误率

[原段与读图](<../assets/library.html#R22/论文结论专项对读.html>) · [图 11 与表 II](<../assets/library.html#R22-F11~R22-T2/课题组论文逐图对读.html>)

**读法**　原 Summary 用一句话从跟踪准确率走到良率。改写用同一感放的开关对照，留下最终读出结果和对应开销。

> Dynamic bias optimization tracked changes in the optimal read bias of a simulated 1-Mb MRAM. With the same OCSA readout, the maximum bit error rate over 25–125 °C fell from 3.45 × 10⁻³ to 8.71 × 10⁻⁵. The macro area increased from 0.321 to 0.334 mm² and the read energy from 0.82 to 0.87 pJ/bit.

> In OCSA simulations over 25–125 °C, dynamic bias optimization reduced the maximum bit error rate from 3.45 × 10⁻³ to 8.71 × 10⁻⁵ while increasing read energy from 0.82 to 0.87 pJ/bit.

**取舍**　表 II 的 OCSA 两列给最大 BER、宏面积、读能量和相同的 6.0 ns 读时。按列复算，误码率降到原来的约 1/39.6，宏面积增加约 4.0%，读能量增加约 6.1%。正文的功耗措辞与表中的能量单位分开。

## R30　让候选窗口承接电阻和电容的矛盾

[原段与读图](<../assets/library.html#R30/论文结论专项对读.html>) · [图 6](<../assets/library.html#R30-F6/课题组论文逐图对读.html>)

**读法**　原末句给四项尺寸。若正文与结论的单项方向矛盾，先保留图能支持的综合选择，退回两幅面板核查。

> TCAD simulations identified the spacer region as a major contributor to parasitic resistance. At a fixed off-state current, the trade-off between drive current and gate-to-drain capacitance favored fin widths of 5.1–5.3 nm among the geometries examined. This interval provides a starting point for a joint sweep of fin width and spacer thickness.

> At a fixed off-state current, the simulated drive-current and capacitance trade-off favored the 5.1–5.3 nm range within the fin-width sweep.

**取舍**　图 6(a) 与原结论的降阻方向存在冲突。这里用图 6(b) 的 DC 与 AC 取舍，明确写成下一轮候选窗口。没有单独归因于降阻。

## R32　同一状态的同步观察先于机理推断

[原段与读图](<../assets/library.html#R32/论文结论专项对读.html>) · [图 3](<../assets/library.html#R32-F3/课题组论文逐图对读.html>)

**读法**　原文用 may stem from 为多因素解释留出空间。将同步观察单列一句，能使已经看清的现象更有力度。

> Simultaneous Hall measurements and magnetic imaging linked the intermediate Hall plateau to a tilted multidomain configuration during reversal. The images revealed a spatial pattern that the electrical trace alone could not resolve. Separating the contributions of interfacial interactions and local pinning will require additional controls.

> Synchronized images resolved the tilted multidomain configuration associated with the intermediate Hall plateau.

**取舍**　新增信息是电学平均量没有的空间对应。短版可以不写推测，若主张特定作用占主导，补能区分各因素的实验。

## R33　让不同量纲的证据共同支持一个解释

[原段与读图](<../assets/library.html#R33/论文结论专项对读.html>) · [图 3 与图 4](<../assets/library.html#R33-F3~R33-F4/课题组论文逐图对读.html>)

**读法**　原句以 consistency between 并置计算和观测。新稿可先写响应，再写独立的计算结果，最后说明为何两项合起来有用。

> In junctions with a 3-nm MgO barrier, a negative TMR component emerged at sufficiently negative gate bias. Angular measurements also revealed a change from twofold to fourfold symmetry. Together with the calculated interfacial states, these observations support an interface-based interpretation of the anomalous response.

> The bias dependence of the negative TMR component and the change in angular symmetry both support a role for interfacial states in thick-barrier junctions.

**取舍**　偏压实验与能级计算保留各自单位。末句用 support，说明证据相容，未声称排除了所有替代机制。
