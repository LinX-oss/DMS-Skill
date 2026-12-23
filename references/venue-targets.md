# 新投稿方向的图表与文字安排

这些是从器件、建模与 EDA 方向扩展的候选刊会，独立于[原 39 篇的载体目录](venues.md)。核对日期为 2026-12-23。只在本篇明确选择该刊会、相同年份和稿型时使用对应条目。未查实项留待核，不代填数值。下文的图序与写法是本技能的建议。

**每稿记录一行**　刊会全称和年份｜稿型、track 与阶段｜提交物｜页数及计入项｜图文位置、字号和模板｜摘要字段、关键词｜匿名及补充材料｜官方出处和核对日期｜待核项。换届、换轨、改稿型、接到修回或录用通知、官方模板更新、系统显示冲突、正式提交前，重新核对适用文件。冲突时记录两处原文与阶段，先完成共同允许的部分。

## 期刊

### IEEE Transactions on Electron Devices · TED

**待核。** 已定位 [2026 年 5 月作者说明的书目记录](https://search.napstic.cn/literature/periodical/0220260900189375) 与 [原刊作者说明 DOI](https://doi.org/10.1109/TED.2026.3684700)。本轮未取得当前完整投稿条款。需从当期作者说明和实际系统核对 Regular、Brief 或专刊对应的初投、修订长度、文献计入、摘要、关键词、评审匿名、图及补充材料。EDL 的篇幅、旧转载的页数和付费分界均不能替代核查。

**图表取舍。** 动态模型先给同器件的输入历史和机理，再给原始响应、残差、独立轨迹和旧模型不能解释的区域。工艺优化分开器件实测、工艺仿真和电路推算。表里保留尺寸、温度、偏置、提取定义和不确定度。若只验证静态拟合，摘要限于已测静态条件。

### IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems · TCAD

**已核。** [IEEE CEDA 投稿说明 B、E 及审稿政策](https://ieee-ceda.org/publications/tcad/tcad-paper-submissions) 对 Regular Paper 规定 IEEE 双栏、最小字号 10 pt、总长上限 14 页。修回加入照片和作者简介也要在上限内。稿内摘要 100–250 词，提供索引词及 4–8 个关键词。评审采用单匿名。图形摘要可选，须同行评审。扩展会议稿要在正文和附信写明旧版与实质新增内容，复核该页对既往送审、差异比例和披露的要求。

**图表取舍。** 先用流程图锁定相同输入和验证器，突出算法在何处分岔。结果主图在相同预算比精度或相同质量比成本。独立列出人工回退、调参、失败和工具链。无统一计时时改走[覆盖图](figure-storylines.md#coverage)。器件 TCAD 指仿真工具或方法，单纯使用这类工具不能说明论文适合该期刊。

### ACM Transactions on Design Automation of Electronic Systems · TODAES

**部分已核。** [ACM 提供的期刊 LaTeX 模板](https://www.overleaf.com/latex/templates/association-for-computing-machinery-acm-generic-journal-manuscript-template/yffvrvzbhhpt) 的送审模式使用 acmart 的 manuscript 选项排单栏。按 [TODAES 作者指南](https://dl.acm.org/journal/todaes/author-guidelines) 和对应特刊通知复核。该刊当前常规稿页数、超长处理、匿名、摘要限制、扩展会议稿要求本轮未取得可核全文。ACM 通用模板只用于起排。不要照抄 DAC 的六页版面或将其他期刊的扩稿比例套入。

**图表取舍。** 用输入、算法、输出与复核路径讲清自动化贡献。对照表区分已报告功能与本次复现结果，消融只比较共用预算的配置。附录承接实现和复现细节，主文保留支持核心结论的失败组与代价。

## 会议

### Design Automation Conference · DAC 2027 Research Manuscripts

**已核。** [DAC 2027 研究稿说明](https://dac.com/2027/program/research-manuscript-submissions) 分系统摘要登记与全文两阶段。摘要约 100 词，点清贡献、影响和结果。稿件采用 IEEE 双栏 9 或 10 pt，正文最多 6 页。所有文献另置于同一 PDF 的 1 页专用文献页，该页只放文献。为终稿署名和致谢预留空间。匿名稿、摘要及 PDF 元数据清除身份线索，自引以第三人称保留真实书目。Engineering Track 另查。

**图表取舍。** 摘要优先写一个有参照的结果。第一张图定位当前流程的瓶颈和新增动作。把条件与失败计数挪到正文内主表，文献页不能放补图。大规模结果用全体分布加一个代表案例。

### International Conference on Computer-Aided Design · ICCAD 2026 Regular Papers

**初审已核。** [当届征稿说明](https://iccad.com/2026/authors/call-for-papers)及[正式 CFP 第 4–5 页](https://confcats-siteplex.s3.amazonaws.com/iccad/files/iccad26-cfp_web-17.pdf#page=5) 分摘要注册和全文。双盲，PDF 可选取文字，图内字体嵌入。正文至多 8 页，含摘要、图和表，另允许 1 页文献。双栏，9 或 10 pt。匿名同时查图、摘要、PDF 内嵌数据及代码入口。摘要单独词数待核。

**录用阶段另核。** [ICCAD 2026 终稿指南](https://iccad.com/2026/final-author-instructions) 指定 ACM 会议模板。常规和受邀稿的免加页范围为 6 页正文及 1 页文献，另有附条件的加页安排。两阶段规则不可互换。次年投稿需查新届。

**图表取舍。** 初稿即给一个六页内容版的取舍次序。保留同任务主结果、规模变化和失败统计，把逐项参数收进表。不要计划用录用后才增加的实验来支撑送审主张。

### Design, Automation and Test in Europe · DATE 2027 D / A / T / E

**已核。** [DATE 2027 研究论文说明](https://www.date-conference.com/call-for-papers) 的上述四条研究轨要求 PDF，最多 6 页正文，可额外加 1 页纯文献。A4 或 Letter，双栏、单倍行距、Times 或同类字体，最小 10 pt，不压行距。避免 Type 3 字体，初稿不放页码和版权行。双盲，隐去作者、单位及项目致谢。若被接收为 extended abstract，再按 2 页正文加 1 页专用文献重新组织。系统摘要词限待核。

**图表取舍。** 先按贡献选轨。质量、能耗和时间须取同一负载和验证条件。精简版留一张包含方法差别、实证比较和失效边界的组合图。把对照协议简化成可读表注，删掉重复流程说明。

### IEEE/JSAP Symposium on VLSI Technology and Circuits · 2027 Regular Paper

**已核。** [作者指南](https://www.vlsisymposium.org/authorsguide.html)和[该届 Letter 常规稿模板](https://www.vlsisymposium.org/files/author/VLSI2027_Letter-size-regular_paper_template_and_guideline_for_authors_V1.pdf) 采用整 3 页，第 1 页以文字为主，第 2、3 页各保留固定的 2 × 3 图格及格线。首页放不下文献时可用第 3 页一格。图内文字至少 8 pt。模板摘要 60–150 词，关键词可选。图注在下，表题在上。另核线上摘要字段、匿名与实际提交阶段。若“VLSI”指其他会议或期刊，重新定位。

**图表取舍。** 先按每格一个问题试排。第二页放器件或结构、机制和公平参照，第 3 页放主结果、扩展工作点、代价及可比性表。需要多个视角时在固定格内组合小面板并查最小字。若贡献是同频能耗，将可达工作点和总功耗放在相邻格。图格数不能推成论文必须有同样数量的独立图。

## 尚未确定投稿去处

先给不依赖版面的主张与证据。对同一研究可准备两种组织方式。器件长文把假设、物理量和独立验证展开，自动化短稿把流程分歧、总体覆盖和成本放在最前面。每种安排都指出压缩后仍需保留的条件与代价。目标明确后才把该届规定写入版面清单。
