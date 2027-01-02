# academic-narrative-writing · v2.6.0

中英文研究论文、方法与理论论文、综述、图表、学术审阅、基金、方案、翻译及审稿回复。对复杂材料独立提炼发现、回查反例和跨节依据。只依可取得的材料作判断，不代替外部核验或研究者的决策。

## 安装和确认

从[正式发布页](https://github.com/MinorLiu1205/academic-narrative-writing-skill/releases/tag/v2.6.0)取得 ZIP 与外层 SHA256SUMS.txt，在同一目录运行下列命令。解压到空目录，不把旧版混入新版。

```sh
shasum -a 256 -c SHA256SUMS.txt
unzip academic-narrative-writing-public-v2.6.0.zip
cd academic-narrative-writing
shasum -a 256 -c SHA256SUMS.txt
```

将整个目录放在客户端支持的一个技能根目录下。原有同名目录先完整移至搜索范围外的备份位置，并保存旧配置。检查项目内是否另有锁定版本。重新发现后从新的会话选择 `$academic-narrative-writing`，确认入口为 v2.6.0，再用虚构材料试写。文件校验、目录发现和实际写作分别检查。回退时移出本版，放回完整旧包并核对相关版本设置。其他工具可手动读取入口及所指资料。

## 如何调用

观点稿用 `argument` 检验比较本身能否给出答案。讨论用 `discussion`，涉及文献和参照再加 `sources`。图件用 `figures` 查连线、布局和正文分工。审稿回复用 `response` 核实批评、建议和实际改动，审阅别人的稿件用 `review`。这些操作不运行统计检验，不代画图，也不会自行修改或提交文稿。

> 请使用 $academic-narrative-writing，按审稿来函和已确认的改稿拟答。哪些关切已经有图表可以回答？哪些说法现在还不能写成已完成？只交回复草案。


短任务先分清权限，复杂稿件可按[独立阅读](references/reader-review.md)选择一次有具体目的的复核。无需额外模型、外部账号或联网。多人分工取决于宿主和材料权限，单人复读及模型评阅均不能代替真正的同行判断。

> 请用 $academic-narrative-writing 写一版讨论。读者要决定是否改变现有做法。核实哪项比较能回答这个问题，保留可能改变决定的反例。只交正文。

按需读取连续小节可运行 `python3 -B scripts/route.py --list`。例如 `python3 -B scripts/route.py flow synthesis audit`。`methods` 同时读到操作、概念、复现及协作，单项复核可选 `replication` 或 `roles`。`discussion` 包括研究价值、局限和证据合用，单看讨论可选 `meaning`。`revision` 识别接续底稿。写结果标题或比较时自动带出句间关系，写引用或讨论时带出证据整合，重复小节只取一次，有 NEXT 就按标出的主题和页码继续。核心与主动判断另按入口整篇阅读。按章节取段工具仅用于定位原文，不识别稿件内容，不执行检查或评价质量。不能运行时直接读相应标题。


> 请使用 $academic-narrative-writing 接续本次修订。按已确认的文字改第三段，逐句检查陌生读者读到此处是否已有必要前提，分清不同来源和实际判断者。先给净稿，再说明必须联动的其他位置。

[多轮修订](references/genre-profiles.md#接续已有文字)和[逐句联读](references/revision-checklist.md#逐句联读)适用于相应范围。读者理解不依赖稿外说明。不得将未公开稿件、批注或能辨认原研究的示例带到别的任务。

> 请使用 $academic-narrative-writing 在已定顺序内重写 Results。核对作者的稿外解释，保留关键比较及反例，用已核对的图表承载明细。只交正文。

对应[结果专题](references/results-reporting.md)和[结果六问](references/revision-checklist.md#结果六问)。

> 请使用 $academic-narrative-writing，按这些材料实质重写讨论的开头。独立判断材料能回答什么，保留关键反例。只交两段英文正文。

> 请使用 $academic-narrative-writing 只做忠实翻译。保留不确定性、语序要求和引文号。

从 [SKILL.md](SKILL.md) 进入，每次读[核心章程](references/style-charter.md)。科学起草、实质重写或论证审阅加读[主动判断](references/scientific-judgment.md)，按任务转到对应专题。局部权限不随参考材料增加而扩大。可按需查[详细条款](references/composition.md)与[观察细则](references/observations.md)。长文件分段读取，检查起止行与缺口。

可选读取器仅用 Python 3.9+ 标准库，无需安装依赖。它仅读取本包的参考页，不处理论文。无 Python 时用宿主的分段查看工具。

```sh
python3 scripts/read_sections.py --list
python3 scripts/read_sections.py results-reporting 1
```

每页标有页码和行号。遇到 NEXT 则按指定页码续读，END 表示最后一页；若工具提示截断或行号不连贯，重新缩小读取范围。不要用文件末尾存在推断中间完整。

## 检验与许可

包内提供[171 题](tests/writing-prompts.md)与[对应判据](tests/acceptance-cases.md)。写作时不给判据，96B 单独追加。原 143 题、新增 28 题与匿名评阅见[验收记录](https://github.com/MinorLiu1205/academic-narrative-writing-skill/blob/v2.6.0/VALIDATION.md)。[版本变化](CHANGELOG.md) · [CC BY 4.0](LICENSE) · [署名](ATTRIBUTION.md)。
