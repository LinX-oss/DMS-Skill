# 文件索引

这份索引列出 132 份技能文件和 2 份仓库文档。初次使用请先看[首页](README.md)。新稿优先读通用指南，查范文时再按编号打开逐图卡片。

## 入口与仓库文档



| 文件 | 内容与用法 |
|---|---|
| [README.md](README.md) | 仓库首页。包含样图解读、安装、调用示例和脚本用法。 |
| [FILES.md](FILES.md) | 当前文件索引。按目录查找文档、数据、模板和工具。 |
| [SKILL.md](SKILL.md) | 技能执行入口。按照研究情境、写作单元和所需交付物选择阅读路径。 |
| [agents/openai.yaml](agents/openai.yaml) | Codex 界面显示名称、简短说明和默认调用提示。 |

## assets　图表工具与数据

构建模板需由脚本填入内容，表中用等宽文字标出。实际操作请从 baseline-lab.html 开始。

| 文件 | 内容与用法 |
|---|---|
| [baseline-lab.html](assets/baseline-lab.html) | 可直接在本地打开。六组例题可切换对照，联动图表和英文结果句。 |
| [comparison-brief.md](assets/comparison-brief.md) | 填写主图、定量表、能力表和消融表，确定各自支持的判断。 |
| [conclusion-data.json](assets/conclusion-data.json) | 结论段及逐句标注，供结论专题构建与核查。 |
| `conclusion-reader.html` | 构建模板。结论逐句定位和长短版本练习。 |
| [figure-atlas.json](assets/figure-atlas.json) | 逐图索引数据，保存每篇图表的位置及对应关系。 |
| [figure-lessons.json](assets/figure-lessons.json) | 重点图表的讲解和写法示例，配合逐图对读使用。 |
| [figure-plan.md](assets/figure-plan.md) | 安排全篇图序，记录各面板读数、正文首引、图源和出图检查。 |
| `figure-reader.html` | 构建模板。逐图、逐页及并排对读。 |
| [library.html](assets/library.html) | 原件导航。将文献编号、页码及图表锚点定位到本机文献目录。 |
| [section-five-clips.json](assets/section-five-clips.json) | 第五部分及收尾的原页选区，供提取对读片段。 |
| [section-five-locators.json](assets/section-five-locators.json) | 第五部分正文的定位记录，供回查段落和页栏。 |
| `section-five-reader.html` | 构建模板。第五部分与结论原文对读。 |
| [section-four-data.json](assets/section-four-data.json) | 第四部分比较练习使用的范文和读数记录。 |
| `section-four-lab.html` | 构建模板。第四部分对比图练习。 |

## assets/paired-example　配对教学样例

同一组合成数据，两种纳入条件。

| 文件 | 内容与用法 |
|---|---|
| [pairs.csv](assets/paired-example/pairs.csv) | 8 个合成任务的状态、原值、配对差和判定，适合逐行复算。 |
| [passed.pdf](assets/paired-example/passed.pdf) | 跨栏样图。仅比较双方达标的 3 项误差，保留全部任务结局。 |
| [recorded-gray.png](assets/paired-example/recorded-gray.png) | 灰度预览，检查没有颜色时能否区分方法和结果。 |
| [recorded.pdf](assets/paired-example/recorded.pdf) | 单栏样图。7 项可配对误差与 8 项任务结局。 |
| [recorded.svg](assets/paired-example/recorded.svg) | 可编辑的单栏矢量图，用于检查标记、线型和文字。 |

## scripts　命令行工具

常用的是 compare_pairs.py 和 check_skill.py。构建与专项检查需要本地文献资料，具体命令见[维护步骤](references/venue-examples.md)。

| 文件 | 内容与用法 |
|---|---|
| [audit_fifth.py](scripts/audit_fifth.py) | 核对第五部分与收尾的页区、句序及选定比较。 |
| [audit_figures.py](scripts/audit_figures.py) | 检查图表编号、页框、正文回指、媒体资源及部分读数。 |
| [audit_fourth.py](scripts/audit_fourth.py) | 核对第四部分的段落定位、与第三节的承接及误差表。 |
| [build_catalog.py](scripts/build_catalog.py) | 核对文献清单并构建分类目录与第四部分对比图练习。 |
| [build_closing.py](scripts/build_closing.py) | 从原文页区和笔记构建第五部分与结论对读页。 |
| [build_conclusions.py](scripts/build_conclusions.py) | 构建结论专项对读，连接原文句子、图表和改写版本。 |
| [build_figures.py](scripts/build_figures.py) | 生成逐图对读页面、图表、缩略图和正文选段资源。 |
| [check_skill.py](scripts/check_skill.py) | 检查内部链接、编号和脚本语法。支持校验、指定或重新绑定本机文献目录。 |
| [compare_pairs.py](scripts/compare_pairs.py) | 从配对 CSV 生成图、灰度预览、逐项判定和报告。支持 --demo。 |

## references　章节与方法

按文件名排序。focus 为重点精读，journals 和 conferences 分开记录期刊与会议写法。sentence 系列进一步对照句序与衔接。

| 文件 | 内容与用法 |
|---|---|
| [abstract-cases.md](references/abstract-cases.md) | 39 篇摘要与开头逐句对读 |
| [abstract.md](references/abstract.md) | Abstract 精写课　让读者记住一项优势 |
| [close-reading.md](references/close-reading.md) | 五篇主文的段落推进 |
| [comparison.md](references/comparison.md) | 先决定比较成立的条件，再画出优势 |
| [conclusion-conferences.md](references/conclusion-conferences.md) | 会议结论逐篇逐句　21 篇 |
| [conclusion-focus.md](references/conclusion-focus.md) | 结论精读　同一项结果，长版和短版怎样选择 |
| [conclusion-index.md](references/conclusion-index.md) | 结论选篇与统计 |
| [conclusion-journals.md](references/conclusion-journals.md) | 期刊结论逐篇逐句　18 篇 |
| [conclusion.md](references/conclusion.md) | Conclusion　用最后一段回答读者怎么选 |
| [corpus.md](references/corpus.md) | 课题组论文原文导航 |
| [extended-cases.md](references/extended-cases.md) | 第二批 R14–R39　题目中的承诺怎样落到图和正文 |
| [figure-focus.md](references/figure-focus.md) | 重点图精读　从看图顺序到英文句子 |
| [figure-index.md](references/figure-index.md) | 逐图索引　按研究问题、稿型和出版物选范文 |
| [figure-planning.md](references/figure-planning.md) | 怎样让图本身说明贡献 |
| [figure-production.md](references/figure-production.md) | 从比较问题到可交付的图版 |
| [figure-storylines.md](references/figure-storylines.md) | 换到自己的工作怎样排图 |
| [figures.md](references/figures.md) | 先选图，再写正文 |
| [framework.md](references/framework.md) | 跨课题论文写作框架 |
| [front.md](references/front.md) | 第一课　题目、关键词、摘要 |
| [introduction-conferences.md](references/introduction-conferences.md) | Introduction 逐段精读　14 个会议系列 · 21 篇 |
| [introduction-focus.md](references/introduction-focus.md) | 重点对读　哪些句子让读者期待下一段 |
| [introduction-journals.md](references/introduction-journals.md) | Introduction 逐段精读　9 本期刊 · 18 篇 |
| [introduction.md](references/introduction.md) | Introduction 怎样从前人的成绩写到本工作的价值 |
| [neural-reading.md](references/neural-reading.md) | 专题案例　神经网络、器件建模和工艺优化 |
| [one-page.md](references/one-page.md) | DMS-Skill　新论文的一页讨论稿 |
| [other-papers.md](references/other-papers.md) | 其余八篇的写法与选图 |
| [reading-map.md](references/reading-map.md) | 原文对读与逐节检索 |
| [rebuttal.md](references/rebuttal.md) | 审稿意见、补图和修回 |
| [review.md](references/review.md) | 导师审阅清单　整篇文章凭什么值得读 |
| [section-five-conferences.md](references/section-five-conferences.md) | 第五部分与收尾逐段读图　会议 · 21 篇 |
| [section-five-endings.md](references/section-five-endings.md) | 39 篇的开头、关键证据和实际收尾 |
| [section-five-focus.md](references/section-five-focus.md) | 从原图读到结论　15 篇精读与英文学写 |
| [section-five-journals.md](references/section-five-journals.md) | 第五部分与收尾逐段读图　期刊 · 18 篇 |
| [section-five.md](references/section-five.md) | 第五部分与全文收尾　从第四节留下的问题写到结论 |
| [section-four-comparisons.md](references/section-four-comparisons.md) | 第四部分的实验与对比图　按参照对象选例 |
| [section-four-conferences.md](references/section-four-conferences.md) | 第四部分逐段读图　会议 · 21 篇 |
| [section-four-focus.md](references/section-four-focus.md) | 第四部分重点对读　图里哪一对数据允许写出这句话 |
| [section-four-journals.md](references/section-four-journals.md) | 第四部分逐段读图　期刊 · 18 篇 |
| [section-four.md](references/section-four.md) | 第四部分　怎样从实验与对比图写出工作优势 |
| [section-six-seven.md](references/section-six-seven.md) | 长文从第五部分写到结论之间　JSSC 三篇逐段对读 |
| [section-three-conferences.md](references/section-three-conferences.md) | 第三部分逐段读图　会议 · 21 篇 |
| [section-three-focus.md](references/section-three-focus.md) | 第三部分重点对读　先让图承担一个明确的比较 |
| [section-three-journals.md](references/section-three-journals.md) | 第三部分逐段读图　期刊 · 18 篇 |
| [section-three.md](references/section-three.md) | 第三部分　怎样让第二节留下的问题在图上得到回答 |
| [section-two-conferences.md](references/section-two-conferences.md) | 引言后第一个研究单元　会议 · 21 篇 |
| [section-two-focus.md](references/section-two-focus.md) | 重点样本对读　方法怎样从图里讲出来 |
| [section-two-journals.md](references/section-two-journals.md) | 引言后第一个研究单元　期刊 · 18 篇 |
| [section-two.md](references/section-two.md) | Introduction 之后，第一节正文应该让读者相信什么 |
| [sentence-cases-he.md](references/sentence-cases-he.md) | 引言后首节逐句对读　Chang He 署名六篇 |
| [sentence-cases-kou.md](references/sentence-cases-kou.md) | 引言后首节逐句对读　另九篇通讯样本 |
| [sentence-five-he.md](references/sentence-five-he.md) | 第五部分与收尾逐句对读　Chang He 署名六篇 |
| [sentence-five-kou.md](references/sentence-five-kou.md) | 第五部分与收尾逐句对读　另九篇通讯样本 |
| [sentence-four-he.md](references/sentence-four-he.md) | 第四部分逐句对读　Chang He 署名六篇 |
| [sentence-four-kou.md](references/sentence-four-kou.md) | 第四部分逐句对读　另九篇通讯样本 |
| [sentence-style.md](references/sentence-style.md) | 逐句写法　读者怎么从一个已知量走到一项新判断 |
| [sentence-three-he.md](references/sentence-three-he.md) | 第三部分逐句对读　Chang He 署名六篇 |
| [sentence-three-kou.md](references/sentence-three-kou.md) | 第三部分逐句对读　另九篇通讯样本 |
| [title-cases.md](references/title-cases.md) | 首批 R01–R13 的标题精读 |
| [titles.md](references/titles.md) | 标题写作　把最值得比较的差异写进题名 |
| [venue-examples.md](references/venue-examples.md) | 同刊范文对照与新样本学习 |
| [venue-targets.md](references/venue-targets.md) | 新投稿方向的图表与文字安排 |
| [venues.md](references/venues.md) | 先定刊物和稿型，再分配图文 |
| [writing.md](references/writing.md) | 章节如何分工，段落如何衔接 |

## references/figure-atlas　39 篇论文的逐图卡片

R 编号在各章节中保持一致。先看全篇图序，再找特定面板、图注和正文回指。

| 文件 | 内容与用法 |
|---|---|
| [R01.md](references/figure-atlas/R01.md) | 3T1C eDRAM · ISOCC 2024 · 2 页 · 4 图 · 1 表 |
| [R02.md](references/figure-atlas/R02.md) | 深低温温度传感器 · CICC 2025 · 3 页 · 7 图 · 0 表 |
| [R03.md](references/figure-atlas/R03.md) | 低温 DAC · ISCAS 2022 · 5 页 · 11 图 · 2 表 |
| [R04.md](references/figure-atlas/R04.md) | 射频器件建模 · JEDS 2022 · 8 页 · 11 图 · 2 表 |
| [R05.md](references/figure-atlas/R05.md) | 低温基准源与稳压器 · TCAS-II 2026 · 5 页 · 8 图 · 1 表 |
| [R06.md](references/figure-atlas/R06.md) | 低温可调距离 CAM · JSSC 2026 · 14 页 · 18 图 · 3 表 |
| [R07.md](references/figure-atlas/R07.md) | 低温三值存内计算 · JSSC 2026 · 13 页 · 15 图 · 6 表 |
| [R08.md](references/figure-atlas/R08.md) | 低温 EDA 平台 · EDTM 2021 · 3 页 · 8 图 · 1 表 |
| [R09.md](references/figure-atlas/R09.md) | 统计模型与 PDK · JEDS 2025 · 11 页 · 19 图 · 0 表 |
| [R10.md](references/figure-atlas/R10.md) | 低温 VLSI 流程 · ISCAS 2026 · 5 页 · 8 图 · 1 表 |
| [R11.md](references/figure-atlas/R11.md) | 低温数字锁相环 · ICTA 2023 · 4 页 · 11 图 · 2 表 |
| [R12.md](references/figure-atlas/R12.md) | 低阈值工艺 · EDL 2026 · 4 页 · 6 图 · 0 表 |
| [R13.md](references/figure-atlas/R13.md) | 低温栅几何效应 · EDL 2020 · 4 页 · 4 图 · 0 表 |
| [R14.md](references/figure-atlas/R14.md) | 底钉扎 VCMA-MRAM · EDL 2026 · 4 页 · 4 图 · 1 表 |
| [R15.md](references/figure-atlas/R15.md) | 免校准级联锁相环 · JSSC 2026 · 16 页 · 30 图 · 2 表 |
| [R16.md](references/figure-atlas/R16.md) | 4–410 K 温度传感器 · JSSC 2026 · 15 页 · 21 图 · 2 表 |
| [R17.md](references/figure-atlas/R17.md) | 低温宽带放大器 · MWSCAS 2026 · 5 页 · 9 图 · 1 表 |
| [R18.md](references/figure-atlas/R18.md) | 异步 SAR ADC · ISCAS 2024 · 5 页 · 9 图 · 2 表 |
| [R19.md](references/figure-atlas/R19.md) | 级联锁相环噪声与杂散抵消 · CICC 2025 · 3 页 · 7 图 · 0 表 |
| [R20.md](references/figure-atlas/R20.md) | 48 V/1 V 稳压器 · TPEL 2026 · 11 页 · 12 图 · 4 表 |
| [R21.md](references/figure-atlas/R21.md) | 随机数发生器后处理 · APCCAS 2024 · 5 页 · 7 图 · 2 表 |
| [R22.md](references/figure-atlas/R22.md) | MRAM 动态偏置 · TCAS-II 2024 · 5 页 · 11 图 · 2 表 |
| [R23.md](references/figure-atlas/R23.md) | 反铁磁矩控制 · INTERMAG 2023 · 2 页 · 2 图 · 0 表 |
| [R24.md](references/figure-atlas/R24.md) | 跨温区光电二极管 · JQE 2026 · 7 页 · 12 图 · 1 表 |
| [R25.md](references/figure-atlas/R25.md) | 供电噪声估计 · ICSICT 2018 · 4 页 · 6 图 · 2 表 |
| [R26.md](references/figure-atlas/R26.md) | 低温平面电感 · PEAC 2026 · 6 页 · 10 图 · 2 表 |
| [R27.md](references/figure-atlas/R27.md) | 电场调控自旋轨道作用 · Proc. IEEE 2016 · 35 页 · 29 图 · 2 表 |
| [R28.md](references/figure-atlas/R28.md) | 势垒厚度与 VCMA · INTERMAG 2024 · 2 页 · 3 图 · 0 表 |
| [R29.md](references/figure-atlas/R29.md) | 无场翻转 MRAM · IEDM 2024 · 4 页 · 18 图 · 1 表 |
| [R30.md](references/figure-atlas/R30.md) | FinFET 寄生电阻优化 · CSTIC 2023 · 3 页 · 6 图 · 0 表 |
| [R31.md](references/figure-atlas/R31.md) | 全并行 Ising 机 · ISCAS 2026 · 5 页 · 5 图 · 1 表 |
| [R32.md](references/figure-atlas/R32.md) | 磁化翻转成像 · TMAG 2020 · 6 页 · 4 图 · 0 表 |
| [R33.md](references/figure-atlas/R33.md) | 负隧穿磁阻 · TMAG 2024 · 6 页 · 4 图 · 0 表 |
| [R34.md](references/figure-atlas/R34.md) | 室温电荷自旋转换 · DRC 2018 · 2 页 · 6 图 · 1 表 |
| [R35.md](references/figure-atlas/R35.md) | 物理引导解耦网络提参 · MWSCAS 2026 · 5 页 · 8 图 · 1 表 |
| [R36.md](references/figure-atlas/R36.md) | 多线圈无线充电 · TIE 2025 · 9 页 · 18 图 · 3 表 |
| [R37.md](references/figure-atlas/R37.md) | 窄带半导体异质结 · IEDM 2021 · 4 页 · 20 图 · 1 表 |
| [R38.md](references/figure-atlas/R38.md) | 硅上选择性生长 · SIECPC 2011 · 4 页 · 5 图 · 0 表 |
| [R39.md](references/figure-atlas/R39.md) | 兆赫同步整流 · TPEL 2025 · 9 页 · 15 图 · 3 表 |
