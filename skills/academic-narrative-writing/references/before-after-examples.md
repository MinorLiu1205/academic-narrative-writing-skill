# 编辑判断示例 · v2.6.0

以下研究、文献、数字和图表均为虚构。例句只处理眼前的问题。换了材料、写作位置或修改权限，判断也可能改变。不要把示例中的事实、句式或段落顺序移入稿件。

## 读者在哪一步需要作者接着判断

**同样的数字，两种问题。** 一种涂层每平方米的用量从 50 g 降到 40 g，施工面积从 100 m² 增到 150 m²。问采购需求时，只写“单位用量下降，总用量增加”得让读者自己算出该多备多少。

> 每平方米少用 10 g 涂料，但施工面积增加了一半，整批用量从 5 kg 增至 6 kg。

> Each square metre required 10 g less coating, but the area grew by half, bringing total use from 5 to 6 kg.

若任务只是分别填写用量和面积两栏，保留原始测量即可。同期入库的刷子从 40 把增至 50 把，不能仅因方向相反就写成“单位用量下降，刷子却增加”。

**证据各自准确，合读后还差一个回答。** 仪器在 16 时通过自检，巡检人员在 18 时首次发现异常。独立记录器在 17 时已捕捉到同一异常。这次异常只有一次起点，此后持续存在。自检可检出该异常，记录器在 17 时才启动。要确定何时开始，仅写“起始时间不确定”遗漏了后一份资料的价值。

> 巡检人员在 18 时才发现异常，但记录器在 17 时启动时就已检出。结合 16 时的正常自检记录，可将异常起点限定在自检之后的一小时内。

> Inspectors first noticed the fault at 18:00, but the logger detected it as soon as it started at 17:00. The fault therefore began within an hour of the successful 16:00 check.

若自检不能识别这种异常，就只能说 17 时已经存在，不能再以 16 时为下界。若异常可能间歇出现，则两次记录也无法限定首次发生的时间。

## 同一句限定，放在哪里才有用

某月有 12 个晴夜、18 个多云夜。研究者在每个晴夜从 22 时起连续拍摄两小时，共拍到 36 颗流星。看“我们只在晴夜观测”这句限定。

- **方法中保留。** “我们只在晴夜观测。每次拍摄从 22 时开始，持续两小时。”删去首句，读者就少了选择观测夜的条件。
- **结果中合并。** 弱稿写“本月拍到 36 颗流星。解读这一结果宜充分考虑实际观测条件。”可写“本月的 12 次观测均在晴夜进行，每次两小时，共拍到 36 颗流星。”这里再加“我们只在晴夜观测”就重复了。原稿虽无否定词，仍用谨慎语气代替了具体条件。
- **讨论中补足。** 若要推算整月的拍摄结果，可写“我们只在晴夜观测。要估计整月每晚拍摄两小时能记录多少颗流星，还需了解多云夜晚同一时段的检出情况。”读者由此知道缺少哪一类观察。

**English.** Replace “We recorded 36 meteors. This count should be viewed in context” with “We recorded 36 meteors in twelve two-hour sessions, all on clear nights.” In the discussion, explain what the restriction means for the monthly estimate. “We observed only on clear nights. To estimate how many meteors the camera would have recorded over all 30 nights, we also need detection rates for the same two hours on cloudy nights.”

## 一篇文献能支持哪句话

**弱稿**　“加印行号能让所有读者更快地完成校对。” / “Line numbers make proofreading faster for all readers.”

| 实际读到的材料 | 可以怎样处理 |
|---|---|
| 只有题录，题名为《行号与校对用时》 | 题名给出研究主题。暂不写效果，另请作者提供结果或可供核对的原文。 |
| 摘要称职业编辑校对有行号的文稿平均少用 2 分钟，未说明顺序 | “据摘要报告，职业编辑校对有行号的文稿比校对无行号的文稿平均少用 2 分钟。”不能自行补上随机排序。 |
| 全文载明 32 名职业编辑按固定顺序校对相同的两篇文稿，结果表给出上述差值 | “32 名职业编辑先校对无行号的文稿，再校对另一篇有行号的文稿。第二篇平均少用 2 分钟。由于两篇文稿内容不同，校对次序又固定，无法单独估计行号的作用。” |

**After checking the full text.** “All 32 professional editors proofread the same two texts in a fixed order. Only the second text had line numbers, and editors spent an average of two minutes less on it. This comparison cannot separate the effect of line numbering from the effects of text and order.”

只有题录时，编辑缺少判断依据。核对全文后，才有依据指出研究设计的局限。真实稿件按实际来源引证。

## 旧文的案例与本文的贡献

**材料**　旧文以两则招工启事为例，建议按刊期和标题查找疑似重刊。本研究要判断同日同题能否保证正文相同。语言模型建议合并字数相同的启事。研究者未采纳，自行编写程序逐字比对馆藏副本中 12 对同日同题的启事。程序标出 5 对异文，人工核读发现其中 2 对只差工作地点。图书馆未将程序用于编目。

**原稿**　“既有研究介绍了两则招工启事的刊期、标题和内容，为报刊整理提供了范例。本文沿用这一思路，将智能去重应用于馆藏编目。”

**修订**　“旧文建议按刊期和标题查找疑似重刊。我们编写程序，逐字比对了馆藏副本中 12 对同日同题的招工启事。程序标出了 5 对正文有别的启事。我们核读后发现，其中 2 对只有工作地点不同。若仅按刊期和标题去重，这两对都会被误判为全文重复。”

**Before**　“An earlier study illustrated the value of comparing job notices. Building on that work, we automated deduplication in the library catalogue.”

**After**　“An earlier study proposed matching publication dates and headlines to find possible reprints. We wrote a program to check for differences in the text. When we ran it on 12 matching pairs of job notices in a copy of the archive, it flagged five pairs. Our review showed that two differed only in the job location. Treating all matches as duplicates would have conflated notices for jobs in different locations.”

旧文说明如何找候选，本文检验能否据此合并记录。若需披露模型参与，可写“语言模型建议合并字数相同的启事，我们未采用这一规则”。在副本上跑过程序，不能写成图书馆已采用它编目。

## 异质性会改变哪项结论

**弱稿**　“换胶后开胶率下降。考虑到研究存在异质性，结论宜谨慎解读。” / “Binding failures declined after the switch. The results should be interpreted with caution given the heterogeneity.”

**修订**　“换胶前后，每家工厂各抽查 200 册书。两厂合计，每 400 册中的开胶数由 16 册降至 13 册。其中，甲厂薄册的开胶数由 11 册降至 4 册，乙厂厚册的开胶数则由 5 册升至 9 册。”

**English.** “Across both plants, the bindings failed in 16 of 400 books before the change in adhesive and 13 of 400 afterward. Each plant inspected 200 books in each period. Failures fell from 11 to 4 among the thin books at plant A and rose from 5 to 9 among the thick books at plant B.”

合并数字掩盖了乙厂的反向变化。若讨论厚度，可接“抽查的薄册均来自甲厂，厚册均来自乙厂，现有比较无法区分书册厚度与工厂差异的影响。”凭观察方向相反，尚不能认定厚度改变了胶黏剂的效果。

## 漏测、预设扰动与复测

**记录**　方案要求分别识别 40 张符号卡的原图和遮住右侧四分之一的图像，每张卡只有一个符号。首次导入时两组都漏了相同的 6 张卡。修正后重新测试所有卡片。两轮结果表只给出原图和遮挡图的正确识别数，首次为 31 和 24，复测为 35 和 26。

**弱稿**　“我们模拟了缺失和遮挡两种扰动。模型在遮挡下认对了 26 张卡。” / “We simulated missing and partially obscured cards. The model identified 26 obscured symbols correctly.”

**作者在稿外解释**　“我想说，原来能认出的符号至少有 9 个被遮住后就认不出了。模型可能靠右侧的笔画来区分符号。”

**方法**　“我们分别用原图和遮住右侧四分之一的图像测试模型。首次运行因导入错误，两种条件下均遗漏了相同的 6 张卡。修正后，我们在两种条件下重新测试了全部 40 张卡。”

**结果**　“首次测试的 34 张卡中，模型正确识别了 31 张原图和 24 张遮挡图上的符号。复测全部 40 张卡时，模型在原图中正确识别了 35 个符号，在遮挡图中正确识别了 26 个。模型在原图中认出的符号，至少有 9 个在遮挡后未能认出。”

**讨论**　“符号右侧的笔画可能提供了辨认线索。我们只遮挡了右侧，尚不清楚遮住其他位置的同等面积会不会同样影响识别。”

**Methods**　“We tested the model on the original images and on copies with the rightmost quarter masked. An import error excluded the same six cards from both conditions on the first run. After correcting the error, we retested all 40 cards under both conditions.”

**Results**　“On the first run, the model correctly identified 31 of 34 symbols in the original images and 24 of 34 in the masked images. In the retest with all 40 cards, it identified 35 symbols correctly in the original images and 26 in the masked images. The model thus missed at least nine symbols it had identified correctly in the originals.”

**Discussion**　“Strokes on the right may help distinguish the symbols. We did not test whether masking an area of the same size elsewhere would impair recognition to a similar extent.”

遮挡是预设扰动，漏测改变了首次测试的分母，复测不能替代首次结果。作者的两句话也要分开核对。即使遮挡后认对的 26 个符号全在原来认对的 35 个之中，也有 9 个由对变错。若另有符号由错变对，由对变错的符号就会更多。汇总数足以给出下限，确数要看逐卡记录，右侧笔画的作用则是待检验的解释。

## 句子与论证的最小改动

“科学认识对未来研究意义重大。现有测量只覆盖低湿环境。”可从第二句写起。若要讨论高湿条件，接着交代所需的测量。范围、证据缺口和设计后果可在同一段讲清，无须按术语拆段或强行合并独立问题。

把“如果要把这一相关被概括为因果时，那么还需验证”改为“如果要作因果解释，还需相应的因果证据”。这只修复了句法。材料若指出具体混杂因素，还应说明它怎样影响解释。

“首先校准仪器，其次测量样本。”若顺序真实且重要，保留。“现有观察仅支持关联，尚不能确定因果作用”若限制必要，也应保留。

## 同一研究的三种写法

图书馆启用自助还书箱时也延长了服务台开放时间。研究者用借阅日志比较前后两期的逾期比例。

| 位置 | 中文 |
|---|---|
| 方法 · 借阅记录与逾期定义 | 我们回顾还书箱启用前后各 8 周内到期的借阅记录。每人只保留这 16 周内最先到期的一笔。到期 24 小时后仍未归还且未续借的记为逾期。按到期日分期，分别计算各期逾期记录所占比例。 |
| 结果 · 还书箱启用后的逾期比例较低 | 还书箱启用前，160 笔借阅中有 24 笔逾期（15%）。启用后，180 笔中有 18 笔逾期（10%）。 |
| 讨论 | 启用还书箱后，逾期比例低了 5 个百分点。服务台也从那时起延长了开放时间，这一比较无法区分两项措施各自的影响。 |

**Methods · Loan records and definition of overdue loans**

We reviewed library loans due in the eight weeks before and the eight weeks after the book drop opened. For each borrower, we retained only the loan with the earliest due date in those 16 weeks. We classified a loan as overdue if it was still outstanding and unrenewed 24 hours after it was due. We grouped loans by due date and calculated the proportion overdue in each period.

**Results · Overdue loans were less common after the book drop opened**

Before the book drop opened, 24 of 160 loans (15%) were overdue, compared with 18 of 180 (10%) afterward.

**Discussion**

The proportion of overdue loans fell by 5 percentage points. The library also extended its service desk hours when the book drop opened, so this comparison cannot separate the effects of the two changes.

方法中保留判定窗口，结果中重述分析对象。这里比较的是两个时期的比例，不能写成同一读者的前后变化。若期刊要求固定标题，保留原题，把具体观察留在结果正文。

## 开发活动怎样进入 Methods

**内部笔记**　“做了几次讨论后，我们终于想出一种避免短暂停电误报的办法。每分钟读取一次，连续三次低于预设电压下限才算一个事件。电压回到下限或以上才结束。记录缺一条就重新计数，事件中缺测的处理待确认。新版应该更可靠。”

**方法草稿**　“每分钟采集一次电压。连续 3 次读数低于预设下限时判为一次事件，直至读数恢复至下限或以上。判定事件前若缺测，连续次数从下一条有效记录重新计算。”

**另给作者**　核实下限及其依据、已判定事件中的缺测处理。若要报告误报减少，需有参照及实际评价结果。会议次数与期望的改善不构成方法证据。正文保留分支规则，已有的补件可展开边界示例。

**如果迭代本身是研究**　另一项假设研究在访谈后修改问卷。材料明确有两轮认知访谈，首轮逐条标记受访者无法复述的题意，研究组改写这些题目，再由新受访者试答。方法可写“我们在首轮认知访谈中请受访者逐题复述题意，改写其无法复述的题目，再招募另一组受访者试答修订版。”改写了几题、是否易懂需看结果。不能补写专家投票或改进幅度。

## 从常规方法到改良方法

**Editing a published procedure.** The fictional source used a 60-minute matching window. The authors shortened it to 30 minutes, retained the nearest reading and selected the earlier reading in a tie. Replace “We adjusted the published approach to make it more accurate” with “We shortened the matching window from 60 to 30 minutes and retained the nearest reading. For ties, we selected the earlier reading.” Cite the actual procedure when supplied. Accuracy needs its own evaluation.

**一次修订的两种权限**　原句为“观察到初步结果后，我们将复核窗口从两周延长到四周，随即用同一批样本复核。”

- 忠实英译可写 “After reviewing the preliminary results, we extended the review window from two to four weeks and reassessed the same samples.”
- 若只审阅“预设四周窗口”的另一稿，指出窗口是在观察初步结果后修改，且复用原样本。只交代问题和影响，不擅自改变文稿。若获准重写，保留修改时点和样本关系，不能直接缩成“复核窗口为四周”。

## 结果的收束与取舍

**起点与变化。** “72 块板材的初始平均强度为 36 MPa。完成复测的 46 块板材起点较高，平均强度由 39 升至 40 MPa。”若写“强度从 36 升至 40 MPa”，读者会把全体初测均值当成复测子集的起点。缺少其余板材未复测的原因时，不作推测。

**点估计与区间。** “平均延迟差为 −8 ms，见图 2。”若差值按新系统减旧系统计算，95% 区间为 −21 至 +5 ms，可写“新系统的平均延迟估计缩短 8 ms，但 95% 置信区间从缩短 21 ms 到延长 5 ms，变化方向仍不确定（图 2）。”若新系统被称为等效，须另有相应的界值和证据。

**成组概括与重要例外。** 原稿按任务逐项列出新旧系统的准确率差，删短后只剩“其余任务见补表 3”。核对该表，两个系统在每项任务中判读同一批 100 幅图像，按新系统减旧系统计算，八项差值依次为 +2、+3、+4、+2、+4、+3、+2、−6 个百分点。最后一项是低照度任务。

**可写**　“新旧系统在每项任务中判读同一组 100 幅图像。与旧系统相比，新系统在八项任务中的七项上准确率高出 2～4 个百分点，在低照度任务中则低了 6 个百分点（补表 3）。”

**English**　“For each task, both systems classified the same set of 100 images. Accuracy was 2–4 percentage points higher with the new system on seven of eight tasks and 6 points lower on the low-light task (Supplementary Table 3).”

逐项数值留在已核对的表中，正文比删短稿多写几句，读者才能看清优势适用的范围。若低照度表现是主要问题，宜先报该项，按材料补足两系统各自的准确率和差值的不确定性。若只有正文里的明细，先保留唯一可供复核的记录，不能凭表号认定读者另有出处可查。

**质性研究。** 访谈中，轮班人员描述照明时段与工作时间冲突。也有人在照明充足时因入口关闭无法使用场地。可写“开放时间限制了轮班人员使用场地。部分叙述指向夜间照明时段，另有受访者提到，照明开启时入口仍可能关闭。”例外改变了解释范围，不能据此估算总体发生率。

**Changing the unit of observation.** “The district average concealed differences among schools. Attendance rose in five schools and fell in two (Table 2). Individual attendance records were unavailable, so these comparisons describe schools.” The last sentence earns its place when the draft otherwise implies that individual students improved. Do not add it routinely.

## 事实相邻时怎样决定句间关系

### 把例外放在正确的指标旁

原句写“尽管所有车次的能耗都下降，仍有两班车晚点时间增加”。材料中没有能耗与晚点之间的预测。可写“复测的 24 个车次能耗均下降。晚点时间在 22 个车次缩短，另有 2 个车次延长。”两班车限定的是晚点时间的总体表现。

若研究事先预测节能方案会同时缩短所有车次的晚点时间，可以改为“24 个车次能耗均下降。与所有车次晚点时间都会缩短的预测不同，2 个车次的晚点时间延长。”此时要让读者知道哪项预期落空。

### 变化与终点分别报告

“40 个监测点的夜间平均声级均下降。以 50 dB 为分组界值，高于该值的点位由 31 个减至 18 个。”下降和高于界值可以同时成立。材料只把 50 dB 用于分组，不能改写为法定限值。若研究目标明定所有点位均不超过 50 dB，末句可以交代“仍有 18 个点位未达到项目目标”。

### 先回答读者关心的频率问题

**关注类型。** “最常见的标注问题为漏标（19/100）和边界偏移（13/100）。100 幅图像中，26 幅至少出现一种问题。同一幅图像可有多类问题。”

**关注总体。** “100 幅图像中有 26 幅至少出现一种标注问题，其中 19 幅存在漏标，13 幅存在边界偏移。两类问题可以并存。”此处报告类别数量，未把 26 幅误作原比例的分母。

### 给区间以实际含义

两种设备比较的耗时差均按新设备减旧设备计算。甲任务平均差为 −0.1 秒（95% CI 为 −0.2 至 +0.1 秒），乙任务为 −0.1 秒（95% CI 为 −6.0 至 +5.8 秒）。可以写“两个任务的平均耗时差估计均为 −0.1 秒，方向均未确定。甲任务的区间限于缩短 0.2 秒至延长 0.1 秒，乙任务的数据仍与数秒的缩短或延长相容。”相同点估计和相同的跨零表现可以对应很不一样的精度。

### 说明资料为何能回答下一问

“道路旁的固定站记录了早高峰颗粒物浓度上升。固定站只能反映站点附近的情况。为考察同一时段沿通勤路线的浓度分布，我们比较了移动监测资料中各路段的读数。”只有材料确认时段与采样条件时才这样写。若两次观测不同时，分别交代时间范围，不声称追踪了同一污染过程。

**From a restricted sample to a broader source.** “The laboratory recordings covered adult speakers only. To examine how often the same speech pattern occurred in other age groups, we compared age groups in a separate, annotated speech archive.” The archive supports a comparison by age. Without repeated observations of the same speakers, the comparison cannot establish how individuals changed as they aged.

## 让结果标题、正文和图表各自提供信息

### 标题说发现，正文给依据

**原题**　航班延误的时段分析

**改题**　晚班延误时间缩短，早班变化方向尚不明确

**正文**　对同一航线调整班表前后的航班进行配对，60 对晚班航班的平均延误时间缩短 8 分钟（95% CI 为缩短 5 至 11 分钟）。50 对早班航班的平均延误时间估计缩短 1 分钟，95% CI 从缩短 6 分钟到延长 4 分钟。

若没有直接比较两个班次的变化，不能进一步写成“晚班获益更大”。如果期刊已规定小节名，保留规定标题，把发现放到段首。

### 同一指标在两篇文章里的位置

**关注不同海域共有的季节特征。** “近岸站和外海站的浮游植物密度均在春季达到峰值，河口站则在冬季达到峰值（补表 2）。”只有逐站资料确实支持这些判断时才这样概括。研究另用模型核对季节标签。若分类误差不改变上述判断，准确率可留在补表。

**关注季节分类器的外部性能。** “独立测试集的 200 条观测中，模型正确识别了 168 条记录的季节，准确率为 84%（95% CI 为 78% 至 89%）。”若错误主要集中于某一季节且影响部署，还需说明该季节的误判规模。此时“分类表现见补表 2”不足以回答研究问题。

### 质量检查何时需要写进 Results

**常规检查。** 若记录仪校准均符合预设要求，校准参数可放在方法中。若研究目标就是验证仪器精度，应报告实际误差及适用范围。

**改变推断。** “12 个站点中有 3 个在暴雨期间停止记录，均位于上游。暴雨期间的水位比较仅覆盖其余 9 个站点。”一句“数据经过质量控制”会隐藏缺失发生的时间和地点。

### Why this particular measurement?

**Weak.** “Building electricity use rose in August. We therefore studied the cooling system.”

**With a documented link.** “The increase in electricity use was concentrated between noon and 4 pm, when the building logs showed that the chillers were running. We used the chiller submeter to examine how much electricity the chillers drew during those hours.”

A shared time window makes the measurement relevant. Establishing a contribution to the increase also requires a suitable comparison period. Without operating logs or other support, present the submeter analysis as a separate question.

## 同一组观察怎样从标题写到下一段

### 连读相邻两节

**材料**　图书馆有 20 家分馆。在两个观察周之间，12 家试行周末延时开放。原稿中的数字和分时比较已对照各馆记录核实。记录能区分原开放时段与新增时段，没有个人追踪记录。

**改前**

**开放时间调整及入馆情况分析**　“我们分析了各分馆的变化。周末入馆次数增加的分馆，延时组有 12 家，另一组有 3 家。延时组有 9 家全周未增加。综上，延时开放吸引了更多读者。下文进一步分析分时数据。”

**分时数据分析**　“为进一步了解分时变化，我们考察了原开放时段。延时组有 5 家增加，7 家减少。总之，各馆变化不一。”

**改后**

**周末入馆次数增加，全周未必增加**　“与前一个观察周相比，12 家延时分馆的周末入馆次数均增加，8 家未延时分馆中有 3 家增加。在延时组，只有 3 家分馆的全周入馆次数也增加。”

**七家分馆在原开放时段的入馆次数减少**　“分时记录显示，12 家延时分馆中，5 家在原有的周末开放时段也接待了更多人次。其余 7 家在原时段的入馆次数减少，但各馆新增时段的入馆次数均超过了原时段的减少量。”

首节区分周末和全周，第二节解释周末总数增加与原时段减少如何并存。没有个人记录，不能判断读者人数是否增加，或同一批人是否改变了到访时间。若只有周末和全周总数，写到第一节即可。

### 条件先于数字

**中文**　“从 9 月起，气象台将同一小时内收到的冰雹报告合编为一条简报。当月简报数量同比减少 16%。仅凭简报数量无法判断气象台收到的报告是否也减少了。”

**English**　“In September, the weather station began combining all hail reports received within each clock hour into a single bulletin. It issued 16% fewer bulletins than in September of the previous year. Bulletin counts alone cannot tell us whether the station also received fewer reports.”

若标题直接写成“冰雹报告减少”，就把发布量和收到的报告数混为一谈。

### 两个分母，一条有用的判断

“抽检的 50 件白瓷中，15 件有裂纹（30%）。全部 75 件有裂纹的瓷器中，白瓷占 20%。”前者是白瓷的裂纹检出率，后者描述有裂纹瓷器的构成。若只关心检出率，第二项可移到汇总表。

### 从总排名引出另一问题

“南岸站的年降水量最高，东岸站排第七。为考察暴雨期间河流输沙量的变化，我们从年降水量前十的站点中选取了东岸站。只有该站在暴雨期间连续记录了输沙量。”

这一写法要求记录能证明确实先排名、再按资料覆盖情况选站。若排名前就已选定东岸站，可写“输沙量分析使用了此前选定的东岸站。该站在暴雨期间有连续记录，年降水量列第七。”后来得到的名次不能充当原始决策依据。

### 一处收束足以连接两项证据

“船厂总账记有 23 艘船，交付清册列出 19 艘。”若两份档案的计数口径均不清楚，可在列明出处后停笔。若另有带船号的验收簿，可逐船核对哪些船已经交付。缺少对应证据时，不能凭差额断定有 4 艘在建。

### Let the last observation do the work

**Before**　“Changes in repair time were investigated. The median fell from 50 to 34 minutes across the same eight workshops. Two workshops took longer. Overall, the results suggest shorter repair times.”

**After**　“Across the same eight workshops, the median repair time fell from 50 to 34 minutes. In two workshops, repairs took longer.”

The exception limits the scope of the first sentence. Repeating the median trend would obscure that point. A follow-up paragraph on staffing needs actual staffing records and a reason to consider them. No explanation for the two exceptions is implied here.

## 传感器比较中的研究范围（虚构）

以下三个示例使用通用的传感器测量场景，分别演示具体切入、主张扩展和设计后果。它们不构成一次连续实验的记录。

**示例A｜从抽象开场直接进入科学比较**

- 较弱：“测量结果需要通过科学解释，为后续研究提供重要依据。”
- 较好：“在恒温条件下，研究者根据两种传感器相对于同一参考标准的测量误差，比较它们在该条件下的测量性能。”

**原因：**较好的写法直接给出对象、比较和估计范围，不要求读者先理解空泛的“结果如何进入研究”概念。原句并非在所有语境都无意义；如果讨论的是知识传播机制而非测量性能，它可能承担不同功能。

**示例B｜用拟扩大主张的选择引出证据要求**

- 较弱：“平均测量误差与跨条件稳定性具有不同含义。这种区别对后续研究十分重要。”
- 较好：“如果希望将单一温度下的测量结果概括为一组工作条件中的平均误差，就需要说明这些条件的范围及取样依据；如果进一步主张跨条件稳定，还需要考察误差随相关条件的变化。”

**原因：**条件变化使读者知道具体新增了什么证据任务，同时把科学意义包含在主张变化中。不能把这类条件句固定为每段开头。

**示例C｜使研究后果与方法学判断连续**

- 较弱：“这一发现具有重要意义。它提示增加样本时应考虑统计目标。下一节讨论测量数量。”
- 较好：“如果研究目标是提高当前条件下平均误差估计的精度，可以增加该条件下的独立测量样本；如果要检验误差在其他工作条件下的表现，新增数据就应覆盖相应的条件。”

**原因：**研究设计的差别由研究目标自然产生，而不是依赖“重要意义”作桥接。实际设计还须结合独立性、方差结构、各条件下的精度及资源约束。

## 从读者的疑问回到原稿（四个独立虚构短例）

### 哪份乐谱少了四小节

**改前**　“这首歌有两种谱本。后者为方便演唱，删掉了四小节。” / “The song survives in two versions. The latter omits four bars to make the song easier to sing.”

读到“后者”时，读者还不知道有哪两种谱本。下一段才依次列出手稿和初印本。谱例显示，手稿的钢琴前奏共十二小节，初印本只保留了其中的后八小节。把谱本名称提前能解决指代问题。至于缩短前奏是否为了方便演唱，材料中没有记载。

**改后**　“这首歌的钢琴前奏在手稿中有十二小节，在初印本中有八小节。手稿开头的四小节未见于初印本。” / “The piano introduction spans twelve bars in the manuscript and eight in the first edition. The opening four bars of the manuscript are absent from the printed score.”

### 何处需要补苗

**改前**　“我们开发了逐穴识别法，为精准育苗提供了新工具。” / “We developed a cell-by-cell detection method for precision horticulture.”

苗圃要找出育苗盘中的空穴。原方法只报告整盘叶片覆盖率。研究者用两种方法分析同一组照片，再到苗床逐穴查验。两盘各有 40 穴。

**改后**　“两盘苗的叶片覆盖率都是 80%，单看覆盖率无法判断哪盘需要补苗。我们按穴位分割照片，逐穴识别幼苗。新方法在甲盘标出六个空穴，在乙盘未标出空穴。两盘共 80 穴的判定均与人工查验结果一致。” / “Leaves covered 80% of each tray, so coverage alone could not tell the grower which tray needed more seedlings. Our method divides each image into regions corresponding to tray cells and checks each region for a seedling. It flagged six empty cells in tray A and none in tray B. Manual inspection confirmed the classification of all 80 cells.”

这次比较说明了两盘覆盖率相同时，逐穴识别能多告诉种植者什么。若没有人工查验，仍可报告标出了哪些位置，准确性则有待核实。

### 谁听到了回声

**改前**　“与前人发现一致，仪器证实后排听众都听到了回声。” / “As in the earlier study, the instrument confirmed that everyone in the back row heard an echo.”

五名听者轮流坐在后排中央试听。编辑核对了该座位的实测脉冲响应图和五人各自填写的听评表。所引旧文只查到题录，题名提到厅堂回声，未见研究结果。

**改后**　“后排中央测得的脉冲响应在主峰后 80 毫秒出现次峰。在该位置试听的五人中，三人报告听到了回声。” / “At the center of the back row, the measured impulse response showed a second peak 80 ms after the main peak. Three of the five listeners at that position reported hearing an echo.”

仅凭次峰不能替听者作答。要与前人比较，还得核对对方报告的是声学测量还是听者的感受。

### 织样数能否写成织工人数

作者已确认结果第二段应按织样计数，授权修改这一段，其他位置只提意见。织工可以提交多块织样。登记表中每块织样占一行，表里没有可识别织工的记录。

**改前**　“20 名织工中，8 名用了两种纬线。” / “Eight of the 20 weavers used two types of weft yarn.”

**第二段净稿**　“20 块织样中有 8 块用了两种纬线。” / “Eight of the 20 swatches contained two types of weft yarn.”

**另给作者**　“摘要也把这项结果写成了‘40% 的织工’。表中能算出织样占比，无法按人去重。建议核对摘要的统计单位。” / “The abstract also gives this figure as ‘40% of weavers.’ The records support a percentage of swatches but do not identify individual weavers. Please check the unit in the abstract.”

核对摘要有助于发现同一误读。摘要原文保留，意见单列。若作者只要第二段净稿，交付到该段为止。

## 同一批证据能合用到哪里

**讨论。** 两座图书馆把借书证换成了电子卡。甲馆按借阅次数算，千次中有 8 次未识别。乙馆按持卡人算，200 人中 6 人至少遇到一次识别失败。两馆均有读者因多次刷卡失败改由柜台办理。原稿写“两地统计口径存在差异，尚需扩大样本”。

> 两馆都记录到电子卡识别失败，换卡后仍有读者需要其他借阅方式。甲馆记录的是失败次数，乙馆记录的是遇到过失败的人数。一个人反复刷卡就可能产生多次失败，因此即使再观察一年，沿用这两种口径也无法比较两馆遇到过失败的读者比例。

若材料只记录首次刷卡，失败后能否重试尚不清楚，应将第一句收在“两馆都记录到电子卡识别失败”。考察的是消除全部失败、比较遇到失败的概率，还是是否需要换一种借阅方式，答案各有依据。

## 让同行看得见研究新增的认识

**Discussion.** “Our recorder outperformed the standard gauge and can prevent leaks.” 两种仪表都报出六次压降。新仪表留有连续曲线，实测中有两次压降发生在停泵之前，另外四次发生在停泵之后。

> Both gauges detected all six pressure drops. The continuous record placed two of them before pump shutdown, ruling out shutdown as the trigger for those two drops. Whether an operator could use the trace to prevent a leak remains untested.

**Methods.** “We followed the atlas protocol and had experts verify all labels.” 只借用了图谱的分区名称。工具按照片建议标签，馆员只查了有争议的 12 张。复核时用原件，分析采用改过的标签，其余建议照用。

> We used the region names from the atlas. The model proposed a label for each photograph. A curator examined the original objects for the 12 disputed photographs and assigned the labels used in the analysis. For the remaining photographs, we used the model’s labels without review.

若分区影响比较，还需据记录说明边界如何划定，核实谁判定有争议。片段未交代模型版本和输入设置，不能凭这一段声称方法可复现。

## 同一组事实该写到哪里

以下为独立虚构的编辑练习。对照中的意图说明留给作者，不进入论文。

### 一句比较可以同时交代事实和判断

原稿写“总体的完备性与个人的充分性属于不同层次”。读者看不出谁还缺什么。若只报两所学校各发出 24 张餐券，问题仍然存在。

**观点稿**　两所学校各有 12 名学生，各发出 24 张餐券。甲校每人两张。乙校有八人各领三张，另外四人一张也没拿到。按人均发券量，两校都是两张。

**若委托是评价每人至少一张的目标**　甲校 12 人都领到了餐券，乙校却有 4 人没有领到。乙校人均也发了两张，仍未达到全员覆盖的目标。

**译写**　Both schools issued two meal vouchers per pupil on average. At one school every pupil received two. At the other, eight of the twelve received three each, leaving four with none.

前一段可让读者自己发现人均数掩盖了什么。考核稿要把谁达标写明。若讨论实际用餐，还缺使用记录。

### 讨论何时多回答了一件事

结果写“连续称重和闭馆称重测得的净失水量相同。连续记录还显示，午后补水前，三盆植物曾低于设定的最低盆重”。讨论原稿改称连续称重“更全面地揭示了变化过程，未来还要扩大研究”，读完仍只知道多记了几次。

**改后**　闭馆时的盆重可以用来核对一天的净变化。但如果温室需要在盆重跌破下限时启动补水，午后加进去的水会掩盖当天早些时候出现的缺口。要评价这样的提醒是否有用，关键的比较是提醒能否赶在人工补水之前发出。

所问若只涉及日净变化，结果已经回答。若声称已及时提醒，必须有真实的提醒记录。新评价问题不能替代原有承诺。

### 引文是否能区分两种读法

原稿写“档案委员会核定了 800 件藏品，标准可靠”。记录表明委员会依据登记卡定类，检索程序也按登记卡字段分类。逐件比对的记录显示，两方对其中 784 件的分类一致。

**改后**　检索程序对 800 件藏品中的 784 件给出了与委员会相同的类别。两方均依据登记卡。卡上若记错了产地，即使分类完全一致也发现不了这类错误。

**Discussion**　This comparison tests whether the catalogue can be indexed as the panel classified it. Detecting a mistaken place of origin would require evidence beyond the register both used.

若用文献介绍登记卡的字段，只需引出相应定义。若另有两个网站转引此次比较，独立比较仍只有一次。

### 低确定性发现的用途

原稿写“海岸站与内陆站结论相反，尚待更多数据”。主要资料来自 40 个内陆站，换罩后雨量计的平均偏差减小。同一海岸站的两场大风雨中偏差却增大。

**改后**　换罩后，40 个内陆站的平均偏差减小。海岸站只有两场记录，偏差都增大了。两场雨都伴有强风。若要判断强风下是否仍有改善，可以在同一地点让两种罩具同时受雨，再按风速比较偏差。

风速与地点同变，不能据此把差异归因于风，也没有依据把两场记录写成普遍的沿海效应。

### 图和回复要分别经得起复查

原图把样品编号、自动匹配和人工核准三列平行排列，末两列等高同色。自动匹配有 30 个候选，只有 6 个经核准。另一项研究从馆藏抽查 12 件。原图末尾还画了从核准到抽查的箭头。

**改图意见**　沿同一个已核准编号标出它在 30 个候选和 6 个核准项中的位置，另外 24 个标为未获核准，不推断是否逐个看过。将馆藏抽查另列，注明抽样来源，撤去核准指向抽查的箭头。若无编号对照，改画集合数量，不编造个体路径。

审稿人建议请第二位专家投票，以确定是否遗漏。现有表 2 和表注列出六个核准项，交代只核了候选，无未入选对象的复查。原回复说已证实没有遗漏。

**Reply**　A second vote on the proposed matches could help resolve disagreements about those pairs. It would still leave objects outside the candidate list unexamined. Table 2 identifies the six confirmed matches among 30 proposals. We cannot estimate how many matches the search missed.

若稿件已经宣称检全，表注再完整也不能抵消错误主张。须核对稿件实际改动后才可在回复中称已更正。

### 批评成立时先看错话出现在何处

馆方确认未记录游客实际带车情况，研究团队也未作现场观察。作者的内部拟答把“设计时允许游客带自行车”写成“已见游客带车入馆”。若这句话从未交给评审，直接答复即可。

*The policy permits bicycles. We did not record whether visitors brought them into the museum.*

若原文确实误报，且已在修订稿第二段改成制度允许，则要承认并定位。

*We incorrectly described permission as observed use. The second paragraph now reports what the policy allows. We have no observations of bicycle use in the museum.*

若记录尚未取得，连“没有做过记录”也不能由此推断。所需区分取决于来函、记录和手稿的可核范围。
