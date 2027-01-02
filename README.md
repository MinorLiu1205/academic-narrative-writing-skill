# Academic Narrative Writing v2.6.0

面向各学科中英文 Article 的写作、结构审阅、修订与翻译。覆盖标题、摘要、引言、方法、结果、讨论、结论、图表及补充材料。适配原始研究、理论与方法论文、综述、观点文章，也可按需用于基金与方案。

**版本 v2.6.0 · 2027-01-02 · MinorLiu1205 · CC BY 4.0**

## 两种安排都准时，为什么有人会错过接驳车？

虚构例子。两条线路的车都按时到站，也都在 8 点 57 分到达。9 点的接驳车停在南门。从甲线站台步行两分钟能赶上，从乙线站台要走六分钟，赶到时车已开走三分钟。

若只评准点率，增加一句“准点与换乘是不同的概念”并无帮助。若任务是评价能否换乘，站台位置和步行时间就决定了答案。**这也改变了研究者要比较的对象。** 只记录车辆的到站时间无法判断旅客能否赶上下一班车。

v2.6.0 在[入口](skills/academic-narrative-writing/SKILL.md)和[专题](skills/academic-narrative-writing/references/narrative-logic.md)中处理这一取舍。观点和论证可选 `argument`。讨论用 `discussion`，引文与参照用 `sources`。读者已经知道结果，还能据此改变哪项判断？相反的观察能否改变主结论，又能否指出需要单独研究的条件？

[图件](skills/academic-narrative-writing/references/results-reporting.md#图中的关系能否成立)用 `figures` 核实视觉暗示。[返修](skills/academic-narrative-writing/references/genre-profiles.md#回复审稿人并回查修订稿)用 `response` 回答真正的质疑，再对照交付稿核实已改内容。独立审阅继续用 `review`。本包不代替统计检验、制图或同行裁决。

**实测边界**　同一委托只写一稿时，新版在一则归因争议的答复上得到两位评阅者一致选择，但有三题两位都更喜欢旧稿。接到影响研究判断的修改时，建议把原始材料和净稿分开读一次。可直接提出“先从材料中给出能成立的判断。写完后请另从同行第一遍阅读的角度，找出需要读者自行补算、容易认错对象或缺了比较依据的地方，只回改影响理解和判断的部分。”[原始对照与局限](VALIDATION.md)

## 两种方法都检出了六次压降，新仪表有什么用？

一项虚构研究中，两种仪表都检出了六次压降。若只比检出次数，研究没有显示新仪表的优势。但只有新仪表连续记录了压力，研究者能把压降和停泵时间对齐。**其中两次压降发生在停泵前，停泵就解释不了这两次压降。** 这项观察能排除一个解释。要判断用新仪表能否预防泄漏，还需要实际干预的证据。

v2.5.0 把这种判断放进[讨论](skills/academic-narrative-writing/references/narrative-logic.md#讨论要解释结果改变了什么)。把最有力的替代方法放在旁边，研究给同行多提供了哪一项能够核实的认识？若找不到，允许如实报告。几项研究合起来能否回答问题，也须按读者想知道的是数量、差异来源还是某种解释能否成立分别判断。

写[方法](skills/academic-narrative-writing/references/methods-reporting.md)时，从发现倒查关键定义、引用中实际采用的操作和重做所需条件。分清模型提议、人工审议和真正进入分析的结果。[多轮修订](skills/academic-narrative-writing/references/genre-profiles.md#接续已有文字)以上次确认稿为起点，另用作者认可的叙事检查改稿中有没有丢掉关键解释。见[本轮实写核验](VALIDATION.md)和[上版记录](validation/v2.5.0.md)。

## 如果少写一个“但”，读者要自己补哪一步？

“每平方米少用 10 g 涂料，整批用量多了 1 kg。”两项数据都对，采购人员还要自己找出用量为何增加。施工面积从 100 m² 扩大到 150 m² 后，写成“每平方米少用 10 g 涂料，但施工面积增加了一半，整批用量从 5 kg 增至 6 kg”，才交代清楚这笔账。若是两条无关的库存记录，分开写就好。详见[中英文编辑示例](skills/academic-narrative-writing/references/before-after-examples.md#读者在哪一步需要作者接着判断)。

v2.4.1 沿用[原有的起草与回读方式](skills/academic-narrative-writing/SKILL.md)。比较前后两种读法，保留能提示例外、转换比较条件或说明推论的表达。几个来源只解决了一半问题，也把能确定的那一半说清楚。写作时可以[按任务取用原文](skills/academic-narrative-writing/scripts/route.py)，也可以[分开核对材料与阅读净稿](skills/academic-narrative-writing/references/reader-review.md)。

**亲自试读**　下载[离线匿名查阅页](https://github.com/MinorLiu1205/academic-narrative-writing-skill/releases/download/v2.6.0/ANW-v2.6.0-Reader.html)，用浏览器本地打开。8 组正式包与 v2.5.0 的盲读稿可边查边答，再选更愿采用的版本。个人记录不上传，刷新前请自行导出。为减少先入为主，建议读后再看[正式包逐稿对照](validation/v2.6.0/confirmation/compare.md)和[比较结果](VALIDATION.md)。

## 从第一遍阅读中发现问题

“第二组耗时更短。”如果段尾才揭示两组分别是电话预约和现场排队的读者，第一句的比较很容易读错。把组别提前仍不够。若电话组从接通开始计时，现场组从加入队尾计时，比较所漏掉的等待时间也不同。先看研究记录能支持哪一段时间的比较，再决定正文该说什么。这个虚构例子也可用来[逐句检查上下文](skills/academic-narrative-writing/references/revision-checklist.md#逐句联读)。

v2.3.0 将这项检查与[多轮修订](skills/academic-narrative-writing/references/genre-profiles.md#接续已有文字)结合。已确认的用语有独立的保留理由，事实仍须回查。改动一句时，核对作者真正要保留的含义、读者此处需要的前提及后文引用的结论。见[中英文改写示例](skills/academic-narrative-writing/references/before-after-examples.md)。

## 从材料中找到影响判断的证据

一位研究者发现，两个航站楼合用一套叫号系统，上午未能按时登机的人数相同。他想知道两处旅客面对的风险是否一样。如果一处有 6 人误机、接待 240 人，另一处也是 6 人、接待 120 人，稿件只写“两处各有 6 人误机”就漏掉了关键发现。后一处的误机比例为 5%，是前一处的两倍。两处使用同一系统，这组观察没有比较启用与未启用系统的效果。

这一虚构例子说明了两次检查。**结论再弱一点，会漏掉什么？再强一点，会越过哪项依据？** 对有根据的差异、例外、机制区分和可推边界主动作答，同时交代什么仍然未知。无需给每段添加总结。

[入口](skills/academic-narrative-writing/SKILL.md)和[核心章程](skills/academic-narrative-writing/references/style-charter.md)供每个任务阅读。起草、实质修订和科学审阅先用[主动判断](skills/academic-narrative-writing/references/scientific-judgment.md)，然后按工作内容阅读专题。整稿按问题分节回查。仅润色、翻译和审阅各守范围。可用[分页读取器](skills/academic-narrative-writing/scripts/read_sections.py)逐页读取本包参考文件，无需安装第三方依赖。

[下载完整安装包](https://github.com/MinorLiu1205/academic-narrative-writing-skill/releases/download/v2.6.0/academic-narrative-writing-public-v2.6.0.zip) · [发布记录与校验值](https://github.com/MinorLiu1205/academic-narrative-writing-skill/releases/tag/v2.6.0) · [安装说明](skills/academic-narrative-writing/README.md)

[全文构思与回查](skills/academic-narrative-writing/references/whole-manuscript.md) · [变更说明](skills/academic-narrative-writing/CHANGELOG.md) · [171 题实写与匿名对照](VALIDATION.md)

### 同一份材料写进三个位置

> **方法 · 展品检索时长**　同一批 24 名志愿者先后使用纸质目录和电子目录，按固定顺序查找同一件展品。计时从读到名称开始，到首次指对展柜编号结束。
>
> **结果 · 第二次检索用时较短**　使用纸质目录时，24 名志愿者的检索时长中位数为 65 秒。第二次使用电子目录时为 38 秒，两次中位数相差 27 秒。
>
> **讨论**　所有人都先用纸质目录，第二次检索时可能还记得展柜位置，因而无法分清工具变化和重复查找各自的影响。

这组虚构材料中，方法写到计时定义即可。结果保留比较依据，讨论指出固定顺序对解释的影响。详见[方法写作](skills/academic-narrative-writing/references/methods-reporting.md)及[中英文对照](skills/academic-narrative-writing/references/before-after-examples.md)。

### v2.6.0 的适用方式

- **全文**保留事实、证据身份、分析单位与必要条件。按委托区分只审阅、翻译、局部润色和实质重写。
- **方法**交代对象、操作、条件与判据。成熟方法点明实际用法，改良方法写明差异，原创方法在正文保留关键规则。开发过程本身构成研究时，交代它提供的证据和真实时序。
- **引言与讨论**回应同一个问题，分清已有贡献与缺口。按核实范围使用文献，说明异质性及真正改变解释的局限。结构式摘要、合并章节、图表和补充材料按具体功能处理。
- **局部编辑**按需查对应专题。医学报告规范提供查核入口，适用范围、版本及期刊要求随具体任务确认。没有全篇必跑的检查流水线。

## 从观察提炼结果

沿用[结果六问](skills/academic-narrative-writing/references/revision-checklist.md#结果六问)，核对主要发现、数据含义、比较范围、研究贡献、删改代价和相邻两节的衔接。获准改写时，核实作者在稿外给出的解释，把数据直接支持的部分写回正文。方法学论文在实例中交代研究实际改变了哪项判断，哪些原有发现仍成立。

- 按需要合并相关判断，或用几段共同回答一个问题。起始条件尽量集中，切换分析人群或单位时说明新口径。首尾承担引导和收束功能，不要求写成同一种句式。
- 描述核心定量发现时说明方向、量级与不确定性。定性研究通过具体材料和反例说明模式，避免虚构频次。
- 多项次要结果可成组概括，核对正文所指的图表与补件确有明细，保留关键分歧。跨研究仅按真实可比范围衔接。保留预设、探索、独立比较与真实分析流程的区别。

### 小标题和段落衔接

让标题、首句和末句各自帮助读者理解一个问题。

> **延时开放的分馆周末入馆次数均增加**
>
> 与前一个观察周相比，12 家延时开放的分馆周末入馆次数均增加，另 8 家中有 3 家增加。延时组 12 家中有 9 家的全周入馆次数未增加。

这个虚构例子中，标题概括发现，首句补足参照，末句说明换成全周统计后结论的适用范围。入馆次数不足以说明有多少人改变了到访习惯。可以直接收段。

- **小标题**优先保留一项能成立的简短判断。也可先提出读者需要知道的具体问题，紧接着给出答案。删去条件会改变含义时，保留条件。
- **段内**通常先写观察，再交代证据让读者多知道了什么。计数规则有变时，可先说明口径。用关键比较或例外收尾，不强加总结句。
- **段间**连读前一段末句与后一段首句。删去重复，补足有依据的联系。多段可以共用一次综合判断。
- **跨来源比较**区分参照与分母、测量范围与数值、实际排序与后续选择依据。

参阅[段落衔接](skills/academic-narrative-writing/references/narrative-logic.md)、[结果写作](skills/academic-narrative-writing/references/results-reporting.md)和[中英文虚构示例](skills/academic-narrative-writing/references/before-after-examples.md)。

## 核心写作约束

- 论证围绕中心问题，依靠事实、证据和研究决策推进。方法可按操作与技术模块组织。
- 充分披露已有方法和结果，清楚呈现对象、条件、步骤、比较、发现及依据。
- 按信息价值取舍限定语，保留影响解释的条件与真实执行状态。
- 保留研究对象、数据身份、关键假设、反证与推论范围。不伪造文献、数值、因果关系或原创性。
- 按思想单位组织段落，让研究后果融入论证，修复句法与指代，避免套用固定结构。
- 先检查科学与结构，再做最小必要语言修改。准确自然的原文予以保留。
- 适配稿型与语言，区分正式正文、内部审计、审稿回复及强制披露。只审阅时不擅自全面改写。

## 完整内容

| 内容 | 用途 |
|---|---|
| [Skill 入口](skills/academic-narrative-writing/SKILL.md) | 调用、优先级及执行流程 |
| [完整章程](skills/academic-narrative-writing/references/style-charter.md) | 共同写作原则、科学底线与授权范围 |
| [主动判断](skills/academic-narrative-writing/references/scientific-judgment.md) | 独立作答、反例、竞争解释和可推范围 |
| [论证与表达](skills/academic-narrative-writing/references/composition.md) · [从观察到解释](skills/academic-narrative-writing/references/observations.md) | 旧章程的 2.2 至 2.32 细则，按内容选查 |
| [全文写作](skills/academic-narrative-writing/references/whole-manuscript.md) | 统筹前后章节、分节起草、中途订正、图文互查 |
| [各节职责](skills/academic-narrative-writing/references/genre-profiles.md) | 同一问题在全篇如何分配 |
| [方法写作](skills/academic-narrative-writing/references/methods-reporting.md) | 设计与实施、开发依据、解释深度、跨节归属和多种研究设计 |
| [报告规范](skills/academic-narrative-writing/references/reporting-guidelines.md) | 医学研究的主规范、扩展、适用边界与原始入口 |
| [科学叙事](skills/academic-narrative-writing/references/narrative-logic.md) | 操作衔接、主张推进与相邻发现 |
| [语言反模式](skills/academic-narrative-writing/references/anti-ai-patterns.md) | 依据语境和信息功能判断 |
| [结果写作](skills/academic-narrative-writing/references/results-reporting.md) | 分母、定量与定性表达、证据分层和跨方法承接 |
| [编辑示例](skills/academic-narrative-writing/references/before-after-examples.md) | 跨学科虚构短例与判断依据 |
| [检查清单](skills/academic-narrative-writing/references/revision-checklist.md) | 科学与读者双向检查、充分披露及免责表达判断 |
| [验收场景](skills/academic-narrative-writing/tests/acceptance-cases.md) | 保留 143 项，新增 28 项 |
| [虚构测试输入](skills/academic-narrative-writing/tests/writing-prompts.md) | 与 171 项判据分别保存，可在不提供答案的情况下实际试写 |
| [安装与使用](skills/academic-narrative-writing/README.md) | 完整导入、调用与文件校验 |
| [验收记录](VALIDATION.md) | 测试范围、发现的问题、复测与文件检查 |
| [版本沿革](VERSION_HISTORY.md) | 写作规则的演变与公开版本范围 |

## 复核本版

公开仓库只用虚构练习。本次稿件、逐题评阅和校验步骤见[验证说明](VALIDATION.md)。[上一版实写](validation/v2.5.0.md)及[研发记录](validation/v2.4.0/iterations.md)保留各次取舍。此前的匿名对照见[v2.2.1 记录](validation/v2.2.1.md)及[v2.2.0 记录](validation/v2.2.0.md)。单次试写差异不能预测所有学科或模型上的性能。用户稿件无需传给本仓库。使用历史版本的复核程序时，请切换到对应版本。

## 使用示例

> 请使用 $academic-narrative-writing 审读相邻两节。逐句指出首次读到这里会误解的对象、依据和比较条件。以前一轮批准的段落为准，只改本次开放的句子，另列范围外受影响的位置。

> 请使用 $academic-narrative-writing 按所给材料分节起草全文。每完成一个问题，检查所用依据和前后文。遇到冲突时区分已核实的更正和待确认的口径，最后核对图表、标题、摘要及结论。

> 请使用 $academic-narrative-writing 修改 Methods。保留真实执行条件和重要偏离，删去研发汇报式铺垫。不要改动其他章节，将影响复现的资料缺口另列。

> 请使用 $academic-narrative-writing 审阅这份 Results。先连读小标题与段首，再对照数据及相邻两节的衔接。指出重复、跳步和结论过宽的位置。只给意见。

> Use $academic-narrative-writing to check whether the title, abstract and conclusions are supported by the same population, comparisons and outcome definitions. Report discrepancies only.

这是一套写作指令与检查资源。事实核查所需的原始材料和工具由具体任务提供。Methods、Results、系统综述报告条目及必需声明，以准确、完整和可复核为优先。

## 许可证与署名

Copyright © 2026 MinorLiu1205。本项目采用 [CC BY 4.0](LICENSE)，允许分享、改编及商业使用，并要求适当署名、提供许可链接及标明修改。详见 [署名说明](ATTRIBUTION.md)。
