# v2.6.0 写作核验记录

**看过数值后，读者能不能做出原来做不了的判断？** 一道档案修复题中，新法少用七分钟，可十件未检查。新法复修率有可能与旧法相同，也可能高出 25 个百分点。读者既要看见节约的时间，也要知道哪一组还缺十件。两版稿件各写清了其中一处，详见[五组逐字对照和另列的编辑稿](validation/v2.6.0/comparisons.md)。

全部材料均为虚构，作者和评阅者为不同上下文中的模型。没有招募真人或评估真实稿件。以下次数反映这次交稿，不能用单次偏好估计模型在其他学科的平均提升。

## 写作、复核和改版

1. [四道开发题](validation/v2.6.0/pilot/review.md)分别用旧包、开发稿、第一候选包试写。内部回信说错，不宜向审稿人承认手稿原来有错。核实稿件版本后再选择改法。
2. 在[第一候选包](validation/v2.6.0/confirmation/first.sha256)上执行[原方案](validation/v2.6.0/protocol.md)。三位写作者分组处理，组内共用上下文，只给[委托](skills/academic-narrative-writing/tests/writing-prompts.md)和写作资源，交稿后逐题对照[判据](skills/academic-narrative-writing/tests/acceptance-cases.md)。首轮旧题 140/143、新题 27/28，合计 **167/171**。题 96 的首稿[封存](validation/v2.6.0/regression/initial.sha256)后再给出[追问](validation/v2.6.0/regression/96B.md)，按一题计。没有把复改改记成首次成功。
3. 首稿分为 [1–36](validation/v2.6.0/regression/01-36.md)、[37–72](validation/v2.6.0/regression/37-72.md)、[73–96](validation/v2.6.0/regression/73-96.md)、[97–125](validation/v2.6.0/regression/97-125.md)、[126–143](validation/v2.6.0/regression/126-143.md)、[144–171](validation/v2.6.0/regression/144-171.md)。[判定和理由](validation/v2.6.0/regression/decisions.tsv)逐题列出。第 97、101、106、160 题分别涉及逐字引用、误添意图、擅定模型类型、例外归属。[单独复改](validation/v2.6.0/regression/edits.md)后四处经独立复核，随后把 101 题的归因限制进一步说清。
4. 新题有意让同一个做法在别处失效。短评可由相同均值与不同迟到次数收住，验收则要判明谁合格。复现委员会的分类可报告一致数，声称取代鉴定员要查参照如何形成。未测目标中最后一个站点和未测独立的野外续航，影响也不同。另考查反向观察、概念辨析、真实转折、图件误导、回复与修订状态、压缩及翻译。
5. 当场注意到的难点又换了[五份新材料实写](validation/v2.6.0/transfer.md)。稿件会从某种记录滑向相近的事件，例如把固定时间内没有输入当成真正离开。对策是把结尾动词换回委托里的动作，观察材料能否支持。两处示例另补了分类比对和实际记录状态的依据。

## 第一候选包的十题匿名比较

[独立命题](validation/v2.6.0/held/tasks.json)、[v2.5.0](validation/v2.6.0/held/base.json)、[不提供写作包](validation/v2.6.0/held/free.json)、[第一候选包](validation/v2.6.0/held/final.json)分别在独立上下文完成。两位评阅者未见[对应关系](validation/v2.6.0/held/key.json)，阅读题目和稿件的顺序互为逆序。其中一位只看输出，另一位先读输出，再查原题和评价要点。

| 评阅 | v2.5.0 单选 | 无包单选 | 第一候选单选 | 并列 |
|---|---:|---:|---:|---:|
| [仅读稿](validation/v2.6.0/held/read.json) | 3 | 2 | 3 | 2 |
| [再核对材料](validation/v2.6.0/held/read2.json) | 3 | 2 | 2 | 3 |

两人都喜欢旧稿把六个站的得分差直接展开。质性访谈中，两人都选无包稿，理由是读完每位受访者的话，立刻就能看到相应的评定。新稿把材料集中到末段，让读者来回找人。模拟租车题中，一位评阅者看到原题后改选旧稿，说明可读性与回答原问题可以分开。保留全部原答，未将同题后改的文字送入盲评。

## 正式包的再次验证

[改动清单](validation/v2.6.0/confirmation/changes.json)可从正式包还原两个早期版本的文件摘要。第一次调整后，另一个写作者[重新作答四题](validation/v2.6.0/confirmation/replay.md)，仍把采样率变化写成意外，也未把到馆困难明确归给丙馆。故将例外归属与新增修饰语的核实提前到入口。此后锁定[最终包与新题](validation/v2.6.0/confirmation/pinned.sha256)。

[最终包的四题重写](validation/v2.6.0/confirmation/second.md)中，第 97、101、106 题的原问题没有再现。第 160 题的线上课归于丙馆，但下一句仍有两种读法。题面末句本身没有明指是哪一馆，判据倾向于丙馆。实际来稿若无法核实，保留“仍有学员无法到馆”的原有范围，向作者核对后再明确归属。**三个问题未复现，第四个仍需编辑判断。** 这组是同题复测，未把全套 171 题再试写一次。

## 正式包和旧版的八个新委托

[命题和证据](validation/v2.6.0/confirmation/tasks.json)由未看过上轮材料的独立命题者编写。[方案](validation/v2.6.0/confirmation/plan.md)与[评阅依据](validation/v2.6.0/confirmation/reader.json)单列。两个写作者分别只用本组材料与相同委托。用各占四次首位的[匿名稿](validation/v2.6.0/confirmation/anonymous.json)做对照。保留[对应关系](validation/v2.6.0/confirmation/key.json)和[五组原文](validation/v2.6.0/confirmation/compare.md)，没有根据评语润色两组首稿。

| 读法 | v2.6.0 | v2.5.0 | 并列或全不选 |
|---|---:|---:|---:|
| [先看稿，后查原始材料](validation/v2.6.0/confirmation/read.json) | 4 | 4 | 0 |
| [反序只读稿](validation/v2.6.0/confirmation/read2.json) | 2 | 6 | 0 |

**这次不能宣称整体可读性超过旧版。** 两人都选新版的 S3。它正面回应了审稿人对两项同期措施的质疑，说明为什么删掉宣传期仍分不出两项作用。两人都选旧版的 S1、S4 和 S5，分别因为保留了对照基数、直接说明哪个解释站不住、给决策者算完了净节省。另四题分歧涉及引入额外计算的时机、正文和图例的分工、保留例外与引语、相互冲突的史料怎样相邻呈现。

### 发现问题后的复查

计算可以直接复核。S1 按校准比例推得 18 × 55/90 = 11，比较照片时用原有影像的 13 处作分母可回答其中几处再次拍到鸟。S2 只有合计下限 11 对，实际交集在 11 到 13 对之间。S3 两个估计相差 35 次，分析时段不同，不能将这个差当成宣传作用。S4 通入空气后即使衍射未检出明显变化，也不能认定结晶度完全不变。S5 的交点为 120 × 1,500 / 16 = 11,250 元，按指定损失计，乙合计少支出 6 万元。S6 两侧各 240 次，慢组权重从 75% 降到 25%，合并均值从 550 降到 470 毫秒。按人比较时，每人的**保留试次均值**增加 20 毫秒。S7 要保留乙自己重视的结果。S8 缺件限于所述馆藏。


另一名编辑只看定稿包、委托和新版初稿，[另行实质回读](validation/v2.6.0/confirmation/edited.json)后改动六稿，保留 S5、S8。S3 点明删掉宣传期同时删掉了延时开放的前三周，S6 把逐人结果放在首位。但 S1 仍沿用全部 18 处作基数，S5 仍让主管自己从 63 万和 57 万算出净差，S7 仍省略乙对修理结果的期待。追加一次通读没有自动补回这些信息。对有争议的段落，应给复核者一个实际要回答的问题，例如“静音时有影像的塘，多少处在播放当天仍拍到鸟？”这样能判断哪一个分母有用。此轮没有重评，也未替换盲评稿。
## 重现写作记录检查与安装包

从包含历史提交的仓库根目录执行。仅下载发布资产或单个标签的源码压缩包，不含核查旧版所需的提交。

```bash
python3 -B -m unittest discover -s validation
python3 -B validation/check_release.py --build dist
python3 -B validation/comparison260.py --release dist/reader.html
```

第一条运行 42 项自动测试，包括跨目录分段、换行格式、专题分流、匿名映射和导出记录。第二条核对旧题和历史记录、两个候选包的可还原性、完整性索引、版本、内部链接以及可重复构建的安装包。第三条按相同顺序重建正式包离线阅读页。程序不能判定论证是否充分。逐题评价来自对原材料和实际成稿的阅读。

离线阅读时，每题先对一稿写出理解，再查阅另一稿，选择一稿、并列或都不选。可跳过，关闭页面前自行导出。若需在自己的本地对照组别，运行 `python3 -B validation/comparison260.py --release --read-export reader-release-v260.json`。去掉 `--release` 可生成或查看早期十题三稿试验，记录格式独立。导出的个人读稿记录不应提交到公共仓库。

安装包 SHA-256 为 `5d12cd656fb06c0d9a495d30bcefc5d50e04b0177b01f5543dfd1b20b09a717c`。核对[变更说明](skills/academic-narrative-writing/CHANGELOG.md)、[安装与回退](skills/academic-narrative-writing/README.md)、[本版试写记录清单](validation/v2.6.0/reviewed.sha256)或[上版记录](validation/v2.5.0.md)。
