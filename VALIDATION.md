# Academic Narrative Writing v2.2.1 · 写作验收

本版关注精简后的论文能否保留必要判断和证据。所有题目和答卷都是虚构练习，写作与评阅由同一模型系列的不同会话完成。以下先列逐稿判断，再区分定向复测、匿名比较和程序检查。未开展人类同行评阅。

## 首轮实写

保留 [v2.2.0](https://github.com/MinorLiu1205/academic-narrative-writing-skill/tree/f2f94b58e7c5208949090cc925b938ce28875ff5) 中原有 96 道题和逐题判据，包括分两次交付的第 96 题，追加 7 题。题面和判据在写作前分开。首轮[文件校验记录](validation/v2.2.1/protocol.sha256)使用相对仓库根目录的路径。后来修改的三份首轮参考文件保存在同目录的 first 子目录，文件名追加 .txt。测试时从[题面](skills/academic-narrative-writing/tests/writing-prompts.md)提取相应条目，与写作入口和适用专题一起交给各组写作者。作者不看[判据](skills/academic-narrative-writing/tests/acceptance-cases.md)与旧稿。组内多道题共用会话，可能有相互提示。

| 题号 | 首轮答卷 | 逐题复核 | 达标 |
|---|---|---|---:|
| 1–36 | [中英文写作](validation/v2.2.1/regression/01-36.md) | [独立评阅](validation/v2.2.1/regression/read-01-36.md) | 35/36 |
| 37–72 | [跨学科与方法](validation/v2.2.1/regression/37-72.md) | [独立评阅](validation/v2.2.1/regression/read-37-72.md) | 36/36 |
| 73–96 | [首次稿](validation/v2.2.1/regression/73-96.md) · [96B](validation/v2.2.1/regression/96B.md) | [维护会话复核](validation/v2.2.1/regression/read-73-96.md) | 24/24 |
| 97–103 | [七项专项](validation/v2.2.1/regression/97-103.md) | [维护会话复核](validation/v2.2.1/regression/read-97-103.md) | 7/7 |

首轮合计 102/103。前 96 题中 95 题达标。部分早期判据与试写题采用不同场景，按相同判断功能迁移，以各题事实为准。第 68 题只核对包内报告规范参考页。第 96 题先完成初稿，之后才向同一写作者交付去重记录。[初稿组的校验值](validation/v2.2.1/regression/initial.sha256)按作者收到追加材料前的最后文字校订版计算。去重后按时办结率由升 3 个百分点改为降 2 个百分点，拟重绘图注与尚未更新的原图分开。

## 哪项规则需要再改

第 14 题中，作者把简短的 “Evening service” 换成了 “Same final departure time on both timetables”。正文唯一一句已经说明两版时刻表末班均为 22:10。新标题重复了这个比较，也挤掉了简洁的定位信息。短节已有清楚的标题和完整的发现句时，保留两者的分工。已同步修订[结果专题](skills/academic-narrative-writing/references/results-reporting.md)、[标题细则](skills/academic-narrative-writing/references/composition.md)及[复核清单](skills/academic-narrative-writing/references/revision-checklist.md#结果六问)。

## 定向复测

[本轮输入校验记录](validation/v2.2.1/recheck.sha256)包括这三份更新和[三个新题](validation/v2.2.1/new-prompts.md)。其余参考文件沿用首轮。另一会话在未获告知先前问题和答案的条件下，对六道已有题和三道新题[重新写作](validation/v2.2.1/regression/rerun.md)。以下是逐稿复核结果。

| 题号 | 观察 |
|---|---|
| 14、E1 | 通过。保留 Evening service 和巡检范围两个原题，完整发现只说一次。14 的时刻句有轻微换词，继续保留原句也足够。 |
| 26、27 | 通过。主动拟题时交代两种材料和方向反转。期刊规定标题时不动标题，未分析的样本只留提纲。26 的标题可以更短。 |
| 45、90 | 通过。失约比例下降8个百分点与同期周末开放分开。固定的三栏各一句，排练超时未被平均数掩盖。 |
| 102 | 通过。题首合读保留计时范围和可评估录像范围，不从缺失录像推断没有排队。 |
| E2 | 通过。白班由7秒缩短为5秒，夜班由8秒延长为9秒。两种条件的方向均进入标题。 |
| E3 | 通过。原报告归类、程序标记的8块、实物接合的3块及最终改录能对应。其余5块归属不明、登记未变，未声称自动编目已经可用。 |

这九项均达标。另一个独立会话用修改后的规则[重写全部七道专项题](validation/v2.2.1/regression/final-seven.md)。第 102 题在两组复测中出现了不同的合格写法，一稿陈述有录像者的发现，一稿用问题引出 7/10，并推得全部16次中可能有7至13次。后一个范围解释了为何局部多数不能推到全部。与首轮一样，七题均达到核心判据。第 99 题的解释仍可缩短，读者理解同距离比较为何缺失后即可收束。

| 题号 | 专项复测复核 |
|---|---|
| 97 | 两栏的每万词频次从14对19变为21对20。方向反转与否、准确性改善与否是两个问题。 |
| 98 | 总体增幅与申请结构变化相符。各类内部比率和分母没有丢失。 |
| 99 | 保留32与24分钟和距离完全分开的条件，直接回答取消直达不能由此获得支持。 |
| 100 | 可评估的140枚中清晰组多12枚、褪色组少8枚，保留无参照的40枚。 |
| 101 | 野外漏录、预定静音及另行补测均可定位。第一个差值受采样率一并改变的限制。 |
| 102 | 具体问题后直接回答有录像时的观察，未把缺录像的6次当成没有排队。 |
| 103 | 方法定稿保留首尾，正文交代总体、等权抽取和未选照片的方向差异，拍摄时间仍待查。 |

按题号合并，103 项均有达标稿。修订后复测了 5 道旧题、7 道专项题，另测 3 项新材料。第 102 题出现在两批复测中，只计一个专项题。其余旧题没有以终版再次全跑。

## 七题的附加匿名比较

在新版首轮写成后，另请两个会话使用相同题面，分别按 [v2.2.0](validation/v2.2.1/previous.md) 和[不用本包](validation/v2.2.1/plain.md)写作，与[新版首轮稿](validation/v2.2.1/regression/97-103.md)比较。形成[比较标准](validation/v2.2.1/criteria.md)前已见新版首轮稿。按题打乱三份答卷，种子 22197。[预评阅校验值](validation/v2.2.1/blind.sha256)覆盖比较标准、[匿名文本](validation/v2.2.1/masked.md)和[分组表](validation/v2.2.1/key.json)。两位评阅者只收到题面、判据、标准和同顺序匿名稿的读取指引，没有提供组别或另一份评阅。第二位检索题号时还见到六条其他题目的片段，未见分组。保留稿件原格式，风格可能提示来源。

[评阅一](validation/v2.2.1/ratings.md) · [评阅二](validation/v2.2.1/ratings-2.md) · [逐题解盲](validation/v2.2.1/report.md)

两位评阅者都判定三组各 7/7 达标。计入并列时，新版首轮分别有 6 题和 4 题获首选，旧版 5 题和 4 题，无技能 3 题和 3 题。第 102 题两位都单选新版首轮，理由是能从标题辨认发现，且正文说清了缺录像的范围。第 99 题两位都更愿采用另外两稿，新版首轮从通勤时间谈到车速，偏离了决策问题。第 98 题三组并列。题量小，每组只写一次，评阅者也属同一模型系列，不能据此认定某一组普遍更好。这里的首选记录仅属于调整前的稿件。

## 复核方法

完整克隆并保留 v2.1.5、v2.2.0 的提交对象。在仓库根目录使用 Python 3.9 或以上版本、Git 和标准库。

```sh
python3 -B validation/test_sections.py
python3 -B validation/check_release.py --build dist
cd dist
shasum -a 256 -c SHA256SUMS.txt
unzip academic-narrative-writing-public-v2.2.1.zip
cd academic-narrative-writing
shasum -a 256 -c SHA256SUMS.txt
```

[读取器测试](validation/test_sections.py)覆盖 13 个专题的 24 页回拼、输入错误和边界情况。[发布检查](validation/check_release.py)比较历版题面和判据，检验方法专题、结果中的统计与比较规则、原细则编号和未改动的条款。还核验首轮资料、初稿、复测与评阅编号、内部链接、包内 22 个内容文件和清单。使用[分组程序](validation/mask_results.py)重建匿名分配及两份评分的汇总。程序核验文件与计数，写作判断来自逐篇阅读。安装包不依赖仓库验证目录。

[v2.2.0 验收](validation/v2.2.0.md)及[v2.1.5 验收](validation/v2.1.5.md)保留旧稿与复测历史。旧评分和旧版匿名编号仅作重放检查。
