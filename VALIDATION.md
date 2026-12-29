# v2.5.0 写作核验记录

若想独立判断，请先下载[离线试读页](https://github.com/MinorLiu1205/academic-narrative-writing-skill/releases/download/v2.5.0/ANW-v2.5.0-Reader.html)，用浏览器打开。可查阅正文再作答，然后比较三稿，允许并列、跳题或均不选。关页前可导出个人记录，页面不上传内容。下文含分组结果。

## 这一轮能确认什么

143 个写作委托中，第一次交稿有 141 个达到题目要求。原有 125 题中 124 题达到要求，新增 18 题中 17 题达到要求。另外两题均有复改，原始判定保留。判据检查的是交稿有没有回答问题、保留事实与边界、让读者跟上并遵守委托权限。**这组结果无法证明新稿比旧稿更好读。** 在另外六题上，两位匿名评阅者的选择差异明显。评阅均由模型完成，未计入人类读者数据。

所有委托和研究记录都是虚构的。见[方案](validation/v2.5.0/protocol.md)、[定稿时的校验值](validation/v2.5.0/frozen.sha256)及[评阅完成后的清单](validation/v2.5.0/reviewed.sha256)。

## 先用五个问题改变写作过程

[开发试写](validation/v2.5.0/pilot/review.md)对照旧版与试行稿，发现只问“软件如何处理缺年号的记录”容易漏掉更早的判断，即本次资料里有没有缺年号的记录。另一题中，规则要求连续三小时故障，缺测两侧各一次故障本身达不到这个标准。即使事件计数规则仍待核实，稿件也能先说明这一点。修改方法专题后，用定稿重新交付五题，两处在本次复测中均得到回应。已用差异文件还原试行稿，逐文件比对相同。开发题不计入匿名比较。

## 实际交稿与复改

四个写作会话按新版入口取用相关规则，只提供[委托](skills/academic-narrative-writing/tests/writing-prompts.md)，不预发[判据](skills/academic-narrative-writing/tests/acceptance-cases.md)。组内共用会话，允许交稿前自行校读。原稿分为[1–36](validation/v2.5.0/regression/01-36.md)、[37–72](validation/v2.5.0/regression/37-72.md)、[73–96](validation/v2.5.0/regression/73-96.md)、[97–125](validation/v2.5.0/regression/97-125.md)与[126–143](validation/v2.5.0/regression/126-143.md)，末两份同一会话。评阅逐题对照材料与成文，见[每题判定及原因](validation/v2.5.0/regression/decisions.tsv)。

- 第 46 题摘要给出纳入的 92 人及配对的 72 人，漏掉计划招募的 100 人。第 137 题图例给了视野损失的判据，但举例可能使读者误把柱后整排座位标上。两位原撰稿者得到明确反馈后[另交修订稿](validation/v2.5.0/regression/edits.md)，分别补全三种人数、改成逐座核对改造前后的可用性和视野。复改均回应了具体缺口。
- 第 96 题先保存按 48 小时口径写成的首稿，写作者完成校读并保存后才读到追加资料。[首稿校验值](validation/v2.5.0/regression/initial.sha256)按校读后文件记录。去除重复记录后，[第二轮稿件](validation/v2.5.0/regression/96B.md)从升 3 个百分点改为降 2 个百分点，图注供重绘，保留未核时限。两轮共计一题。
- 第 128 题即使 8 次缺测全按时，最多 71 次，仍差 1 次。第 129 题只等两格各有可信报告，结论可能改变。两题对缺测资料所作判断不同。第 130 题回放时一座站做到了两座站的定位表现，第 131 题新规则与现行表次序完全相同，不能借旧规则的差距宣称额外收益。

## 匿名比较

[六份新委托](validation/v2.5.0/held/tasks.json)和[读者问题及核对依据](validation/v2.5.0/held/reader.json)由另一个会话独立拟定并[保存校验值](validation/v2.5.0/held/sealed.sha256)。定稿前未据此修改规则。每组在独立会话完成同六题，分别为[旧版 v2.4.1](validation/v2.5.0/held/base.json)、[不提供写作包](validation/v2.5.0/held/free.json)、[新版 v2.5.0](validation/v2.5.0/held/final.json)。每题换用不同字母与次序，每组在各个位置和各个字母上均出现两次。两位评阅者看不到[对应关系](validation/v2.5.0/held/key.json)。

甲只读[匿名稿](validation/v2.5.0/held/anonymous.json)并写下[自己的复述与选择](validation/v2.5.0/held/read.json)。乙先读[反向排列稿](validation/v2.5.0/held/reverse.json)，再核实题意与证据并记录[理由和改判](validation/v2.5.0/held/read2.json)。

| 虚构委托 | 甲 | 乙 | 复读发现 |
|---|---|---|---|
| H1 预约分类 | 旧版 | 新旧并列 | 把观察窗和首次接诊放在一起，能少回看一次定义。 |
| H2 跨年配对 | 旧版 | 新旧并列 | 先说如何处理同分再说移除候选，读者更容易按步骤重做。 |
| H3 离课原因 | 无包 | 新版 | 单一理由要易于归类，争议裁决也要能追到最终分组。 |
| H4 时段与到诊 | 新版 | 无包 | 核对差值与理解请假便利的作用，对首句的要求不同。 |
| H5 调度预测 | 旧版 | 新版 | 一位看重剩余日期的推论，另一位看重决策当时可得的对照。 |
| H6 商铺地图 | 旧版 | 无包 | 约 15% 的折算依赖一址一店。条件已写明，但读者对是否值得再引入一个数意见不同。 |

甲单选旧版四题、新版一题、无包一题。乙单选新版两题、无包两题，另两题新旧并列。首读与核实任务、呈现顺序和评阅会话均有差异。六题各生成一次，两轮共享同批稿件，不能视作十二个独立样本。实际使用仍应优先看读者会在哪一步读错，避免把所有可推算的数字都写进讨论。

## 复核

在含历史提交的完整仓库根目录运行以下命令。第一行运行程序测试，第二行检查版本、历史继承、逐题覆盖、文件校验值与匿名分配并复建安装包。这些程序不能替代阅读交稿。

```sh
python3 -B -m unittest discover -s validation -p 'test_*.py'
python3 -B validation/check_release.py --build build
python3 -B validation/comparison250.py reader.html
```

第三行使用未占用的文件名，可追加 `--rotation 1` 或 `--rotation 2`。本版离线页导出 `reader-reference-v2.json`，可在本地执行 `python3 -B validation/comparison250.py --read-export reader-reference-v2.json` 查看分组。请勿将个人记录提交到仓库。[上版记录](validation/v2.4.1.md)保留在原版本下。
