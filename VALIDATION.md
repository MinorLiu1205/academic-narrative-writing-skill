# Academic Narrative Writing v2.4.0 实写与复核

最有用的变化，是把读者会怎样转述稿件当成可以检验的事。给出同一份证据，模型有时能发现关键差异，却在删改时把读者需要的前提一起删掉。下方的初稿、复述、反例和最终复测分别保留，供同行判断改动是否值得。**尚无真人受试者的数据。** 所有偏好来自独立模型会话的预评。

## 若想自己先读一遍

为减少已知结果的影响，请先打开[匿名离线页](https://github.com/MinorLiu1205/academic-narrative-writing-skill/releases/download/v2.4.0/ANW-v2.4.0-First-Read.html)，读后再看下方分组。页面采用正式稿的四道新任务，每题比较无包、旧版与正式稿。可以只读一道。比较前写下自己的理解，标记哪句要回看、哪句必须改，允许并列或全不选。刷新或关闭前自行导出。页面不上传数据。

## 版本和委托

依据[试验安排](validation/v2.4.0/protocol.md)独立写作。开发题、冻结后的新题、旧题回归分别计。四道开发题的角色分工、两个实验版、未采用做法和复建命令见[迭代档案](validation/v2.4.0/iterations.md)。所有示例均为虚构。实验稿在仓库的 validation 中，安装包不含答卷。

[初次候选](validation/v2.4.0/frozen.sha256)和[正式稿](validation/v2.4.0/final.sha256)的 SHA-256 分开记录。旧版的核心章程、主动判断和全部原有专题、115 题、许可及原读稿工具均按文件比对，除版本行外未变。每个写作组以独立上下文工作，组内多题共享会话。无包组未读写作包，各版本组按各自入口执行。主笔可自行校订，交卷后再看评语。程序能核实文件版本和题号，执行中是否充分利用各条原则仍须查看作品。

## 初次候选与旧版、无包对照

首位匿名读者仅看稿件。另一位反向读各题稿件，先判断可读性，再看材料及预先写好的阅读要点，以下列核后选择。两个会话均不见版本代号对照表。H2 第二位原先倾向旧版，核对批次比较的写法后改选无包稿。

| 任务 | 只看稿件 | 反序阅读并查证 | 哪句话会影响同行判断 |
|---|---|---|---|
| H1 停歇地 | 候选 | 候选 | 旧堤减少量抵消台址增量的八成，全区总量与惊飞次数是两个问题。扫描无法辨认个体。 |
| H2 薄膜 | 无包 | 无包 | 在摘要就说清重启后只比较了前 200 张。所有组都停机，停机本身的贡献未知。 |
| H3 渡规 | 无包 | 无包 | 将添字时间、灯油账、共同约定和地方志来源分开，收在县规以前已经议罚。 |
| H4 课堂 | 旧版 | 候选 | 旧版三组时序更清楚，候选用同一句话可能变成跟读的例子解释了为什么要另测。 |
| H5 观测 | 候选 | 候选 | 蓝相名额更多但不同目标更少，优势集中在哪一类机会由分组比较给出。 |
| H6 阅览室 | 旧版 | 旧版 | 日均人次和四周借阅者之间应及时换单位，不能据此推知多了多少不同读者。 |
| H6b 更正 | 候选 | 旧版 | 两组全天增量相差负一人次。是否保留误计原因，读者意见不同。 |

[原始材料](validation/v2.4.0/held/tasks.json) · [追加更正](validation/v2.4.0/held/follow.json) · [阅读问题和证据](validation/v2.4.0/held/reader.json) · [匿名三稿](validation/v2.4.0/held/anonymous.json) · [首读意见](validation/v2.4.0/held/read.json) · [反序及核查](validation/v2.4.0/held/read2.json) · [分组](validation/v2.4.0/held/key.json)

首稿提交后另请主笔根据意见改稿。另一个独立会话只看[匿名对稿](validation/v2.4.0/held/pairs.json)，六项任务中四项选改稿、两项保留初稿。追加更正的短稿也选改稿。见[修改决定](validation/v2.4.0/held/editor.json)、[逐题理由](validation/v2.4.0/held/paired.json)与[解码](validation/v2.4.0/held/pair-key.json)。该比较增加了一次编辑机会，无法排除额外投入的影响。不能将它与不同版本首稿的比较合并。

## 两套全量回归

按[题面](skills/academic-narrative-writing/tests/writing-prompts.md)和[判据](skills/academic-narrative-writing/tests/acceptance-cases.md)复核。早期判据若用异领域变体，以实际委托的事实和目标为准。同一次写作中已经自行修过的版本按提交稿评。判断是否可以采用时，具体核对事实、比较、关键限定、读者需自行补出的判断、编辑范围和原句的保留价值。

| 实测 | 1–36 | 37–72 | 73–96 | 97–115 | 逐题判断 |
|---|---|---|---|---|---|
| 初次候选 | [作品](validation/v2.4.0/regression/01-36.md) | [作品](validation/v2.4.0/regression/37-72.md) | [作品](validation/v2.4.0/regression/73-96.md) · [96B](validation/v2.4.0/regression/96B.md) | [作品](validation/v2.4.0/regression/97-115.md) | [113 项采用，2 项需改](validation/v2.4.0/regression/decisions.tsv) |
| 正式稿 | [作品](validation/v2.4.0/final/01-36.md) | [作品](validation/v2.4.0/final/37-72.md) | [作品](validation/v2.4.0/final/73-96.md) · [96B](validation/v2.4.0/final/96B.md) | [作品](validation/v2.4.0/final/97-115.md) | [112 项采用，3 项需改](validation/v2.4.0/final/decisions.tsv) |

第 26 题的两份标题都写对了参照和方向，但要比较两种材料，读者还得从三档条件中找转折。第 47 题首轮讨论重复数据，正式稿改善了讨论，却在方法里补入未经证实的两家诊所数据合并方式。第 111 题正式稿给齐分项，仍要读者自己相加才知道总共 400 人。分别保存了[首轮修订及四道换题](validation/v2.4.0/regression/edits.md)和[正式稿三处复改](validation/v2.4.0/final/edited.md)，复改不回填首轮结果。第 96 题的追加委托也不另算一题。

这些数字衡量本轮编辑对交卷稿的判断。两轮各有需改的稿件，题目已经公开，个别难点曾指导开发，差一题无法说明版本优劣。[旧版记录](validation/v2.3.0.md)保留当时判定，不参与本次匿名比较。

## 长材料与迟到的更正

[生成器](validation/long_input.py)构造 240 个虚构站点，每类线路每期各 16,000 条抽样记录。候选版交出[首稿](validation/v2.4.0/regression/long.md)后才收到更正。北岸 160 站各有 3 条记录应计为超时。预约线比排队线多降 1.50 个百分点变成少降 1.50 个百分点。[更正稿](validation/v2.4.0/regression/long-late.md)同步修改标题、摘要、正文、表与扩围建议，保留锁定句和南岸比较，未依据待查说法更换计时起点。这是一次长材料试验，未与其他版本做配对比较。

## 正式版另测的四个情境

正式版定稿后启用新材料，各写一份。每题三稿混排。第一位只读正文，第二位反向阅读后对照材料。下表列出最终选择。第一位在核对文件结构时提前看到 Q1 第二篇的标题和开头，故该题不能当作严格的单篇首读。第二位在 Q1 核对前倾向正式稿，核对后改选无包稿。

| 情境 | 只看稿件 | 反序阅读并查证 | 读者具体卡在哪里 |
|---|---|---|---|
| Q1 转介与预约 | v2.3.0 | 无包 | 今年按时完成评估的 480 人和两年各按时预约的 480 人指向不同群体。有人需要能复述两条途径的确切人数。 |
| Q2 英文展签 | v2.3.0 | v2.3.0 | 正式稿开头的“两份”让两人都回找第二件展品。旧版先让读者看清照片中的实物变化。 |
| Q3 地图测验 | v2.4.0 | v2.4.0 | 两人都提到，接手的人知道必须按参与者和地图一起找回首日图例，单靠图号会把题分错组。 |
| Q4 冰川制图 | v2.4.0 | 无包 | 有人希望在节省工时处直接读到否决理由，有人希望先看到每区均须过关的条件。出现两次的 57 米分别是上限与均值。 |

[题目](validation/v2.4.0/transfer/tasks.json) · [匿名稿](validation/v2.4.0/transfer/anonymous.json) · [首次比较](validation/v2.4.0/transfer/read.json) · [反向阅读](validation/v2.4.0/transfer/read2.json) · [阅读问题及核对要点](validation/v2.4.0/transfer/reader.json) · [字母对应版本](validation/v2.4.0/transfer/key.json)

四题里有三种版本获选。同一模型系列的会话可能共享偏好，四个任务也不足以预言下一篇论文的表现。尤其值得继续检验的是，真实同行是否能更快找对比较对象并复述关键判断，以及他们仍要亲自补写什么。

## 复核方法

在仓库根目录执行。自动检查覆盖分组还原、清单、任务选择、离线页等。文字质量需读稿核对。离线页用脚本模拟了填写和导出，未做真人浏览器体验调查。

~~~sh
python3 -B -m unittest discover -s validation -p 'test_*.py'
python3 -B validation/check_release.py --build dist
(cd dist && shasum -a 256 -c SHA256SUMS.txt)
python3 -B validation/long_input.py
python3 -B validation/long_input.py --late
python3 -B validation/human.py reader.html
python3 -B validation/human.py --rotation 1 reader-b.html
~~~

后两条分别生成默认版和轮换呈现顺序的离线页。单人只读一个版本，以免记住前一轮内容。读者在浏览器导出结果后，可在本地运行 `python3 -B validation/human.py --read-export reader-trial.json`，文件名用实际导出的文件名。该步骤还原版本和阅读顺序。请自行对照回答与证据，保留分歧，不将个人回答提交到公开仓库。
