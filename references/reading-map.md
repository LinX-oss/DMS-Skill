# 原文对读与逐节检索

先选与本篇论证问题相近的一篇，再选同载体同稿型的一篇。需要引用时回原 PDF 看对应页、图与上下文。只有笔记时说明依据。作者署名不能代替实际批注。范文中的数值、作者信息、基金、研究条件及措辞不移入新稿。

- 绘图学习先查[按任务与刊会分组的逐图索引](figure-index.md)，从中只打开有关的 R 编号笔记。可在[本机逐图页](<../assets/library.html#open/课题组论文逐图对读.html>)选“整页”查原版、“全篇”看图序、“并排对读”看两幅参照或“写法”查英文。重点对读时优先查 Chang He 一作 R12、R35，再按任务选合著和通讯样本。图序、版面、图注、正文实际引图次序分别处理。
- 题名与图的对照见 [首批逐题分析](title-cases.md) 和 [新增范文](extended-cases.md)。用户要对读 Chang He 署名文章时查 R05、R09、R10、R12、R24、R35。
- 精读引言按 [期刊](introduction-journals.md) 或 [会议](introduction-conferences.md) 找同稿型案例。对照各段最末与下段最初的对象、条件和动词。按待解决的问题分段，长短随证据和目标版面变化。
- 正文首节按 [期刊](section-two-journals.md) 或 [会议](section-two-conferences.md) 精读。逐句时只加载有关的 [Chang He 等六篇](sentence-cases-he.md) 或 [另九篇通讯样本](sentence-cases-kou.md)。用段号和句序回 PDF，勿从样本频率推定导师的硬性要求。
- 第三部分按 [期刊](section-three-journals.md) 或 [会议](section-three-conferences.md) 读段落、图号和图表页。精读时查 [Chang He 等六篇](sentence-three-he.md) 或 [另九篇通讯样本](sentence-three-kou.md)。用 [对读目录](<../assets/library.html#open/课题组论文分类.html>) 的“第二、三部分对读”核对上一节末句。短稿按真实边界定位。
- 第四部分按 [期刊](section-four-journals.md) 和 [会议](section-four-conferences.md) 定位，逐句查 [Chang He 等六篇](sentence-four-he.md) 或 [另九篇通讯样本](sentence-four-kou.md)。在本地目录选“第三、四部分对读”或“只看实验对照”。用 [交互读图练习](<../assets/library.html#open/第四部分对比图练习.html>) 看换基线后句子应该如何变。图出现的页、正文实际引用和建议配读分开记录。
- 第五部分与收尾按 [期刊](section-five-journals.md) 和 [会议](section-five-conferences.md) 读。逐句查 [Chang He 六篇](sentence-five-he.md) 或 [另九篇通讯样本](sentence-five-kou.md)。在目录选“四、五部分对读”“长文第六、七节”或“只看首尾与主图”。用 [原图、结论原段与改句](<../assets/library.html#open/第五部分与结论对读.html>) 检查哪一项优势值得留到最后，图例、条件、代价和语气是否对得上。没有独立第五节时直接研读真正的结尾。
- 专攻结论时直接查[期刊逐句](conclusion-journals.md)或[会议逐句](conclusion-conferences.md)。[结论原段与主图](<../assets/library.html#R12-2/论文结论专项对读.html>)可按原句定位、看首尾取舍、比较两篇，重点篇另有英文改写。明引与建议配读分开。区分独立研究结论、综述和正文末段。优先对读 Chang He 一作 [R12 与 R35](<../assets/library.html#R12~R35/论文结论专项对读.html>)，再按任务选同刊会案例。
- 句序和正文写法见 [各篇摘要及开头](abstract-cases.md)、[原文段落](close-reading.md) 和 [其他组内样本](other-papers.md)。
- 用户明确要研究神经网络提参或目标正是该专题时，才按需读 [专题案例](neural-reading.md)。当前项目材料只供对应论文使用。一般框架任务无需载入项目数据。

## 范文原页、可迁移性与维护

[回到目录](corpus.md)或[按刊会与稿型选样](venue-examples.md)。内部规则和[图表练习](../assets/baseline-lab.html)随技能提供。原论文、原图资源和五个已生成的对读页由使用者的本机文献目录提供，保留在技能外。原件不可用时依据笔记写作并交代未核项。换课题无需加载任何旧稿或项目历史。

- 点击笔记里的来源进入[文献入口](../assets/library.html)，按图号、页码或句号核对目标文件再打开。若宿主忽略网页锚点，可在技能目录用以下命令查原路径。输出路径未必存在，实际引用时须核实原件。
- 只检查技能本身时运行 `python -B scripts/check_skill.py`。它检查内部文件、Markdown 路由、显式锚点、R 编号与相关页码或面板，不联网。用 `--sources` 加验当前目录的原件摘要、五个成品页是否存在及媒体目录。成品与原始资料逐项一致性用[各专题构建检查](venue-examples.md)。
- 换机后仅一次性检查另一个目录可用 `--library "<文献目录>"`。要持久切换时用 `--bind "<文献目录>"`，通过文件核查后只更新 library.html 中的本机路径。没有成品时先按[样本维护说明](venue-examples.md)重建。原文目录只影响历史对读，日常起稿不需要此步骤。
- 文献导航格式为 `library.html#位置/文件名`。新增 PDF 时在 corpus.md 使用 `[题名](<../assets/library.html#open/实际文件名.pdf>)`。图页、论文页和结论导航由各脚本生成。assets 内旧版 reader 和 section-four-lab 是构建模板，不直接用作成品。

```text
python -B scripts/check_skill.py --locate R22:5
python -B scripts/check_skill.py --locate fig:R12-F5~R12-F6
python -B scripts/check_skill.py --locate end:R35-write
```
