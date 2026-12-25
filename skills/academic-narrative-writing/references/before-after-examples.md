# 编辑判断示例 · v2.2.0

以下研究、文献、数字和图表均为虚构。例句只处理眼前的问题。换了材料、写作位置或修改权限，判断也可能改变。不要把示例中的事实、句式或段落顺序移入稿件。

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

## 异质性会改变哪项结论

**弱稿**　“换胶后开胶率下降。考虑到研究存在异质性，结论宜谨慎解读。” / “Binding failures declined after the switch. The results should be interpreted with caution given the heterogeneity.”

**修订**　“换胶前后，每家工厂各抽查 200 册书。两厂合计，每 400 册中的开胶数由 16 册降至 13 册。其中，甲厂薄册的开胶数由 11 册降至 4 册，乙厂厚册的开胶数则由 5 册升至 9 册。”

**English.** “Across both plants, the bindings failed in 16 of 400 books before the change in adhesive and 13 of 400 afterward. Each plant inspected 200 books in each period. Failures fell from 11 to 4 among the thin books at plant A and rose from 5 to 9 among the thick books at plant B.”

合并数字掩盖了乙厂的反向变化。若讨论厚度，可接“抽查的薄册均来自甲厂，厚册均来自乙厂，现有比较无法区分书册厚度与工厂差异的影响。”凭观察方向相反，尚不能认定厚度改变了胶黏剂的效果。

## 漏测、预设扰动与复测

**记录**　方案要求分别识别 40 张符号卡的原图和遮住右侧四分之一的图像，每张卡只有一个符号。首次导入时两组都漏了相同的 6 张卡。修正后重新测试所有卡片。两轮结果表均只给出了汇总数。

**弱稿**　“我们模拟了缺失和遮挡两种扰动。模型在遮挡下认对了 26 张卡。” / “We simulated missing and partially obscured cards. The model identified 26 obscured symbols correctly.”

**方法**　“我们分别用原图和遮住右侧四分之一的图像测试模型。首次运行因导入错误，两种条件下均遗漏了相同的 6 张卡。修正后，我们在两种条件下重新测试了全部 40 张卡。”

**结果**　“首次测试的 34 张卡中，模型正确识别了 31 张原图和 24 张遮挡图上的符号。复测全部 40 张卡时，相应数量为 35 张和 26 张。”

**English.** “We tested the model on the original images and on copies with the rightmost quarter masked. An import error excluded the same six cards from both conditions on the first run. After correcting the error, we retested all 40 cards under both conditions.”

“On the first run, the model correctly identified 31 of 34 symbols in the original images and 24 of 34 in the masked images. On retesting, it identified 35 of 40 and 26 of 40, respectively.”

只有遮挡是预设扰动。复测改变了分母，不能替代首次结果。复测时两种条件下正确识别的数量相差 9 张。缺少逐卡明细，无法确定有几张卡在遮挡后由识别正确变为错误。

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

**成组概括与重要例外。** “其余任务见补表 3。”若材料给出“八项任务中七项的准确率提高 2～4 个百分点，低照度任务下降 6 个百分点”，把这句放入正文即可。低照度例外限制了普遍改善的主张，可以自然引向按照明条件报告的结果。材料若仅给出图号，先核查原表。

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

### 标题、开头和结尾各解决一个问题

**材料**　图书馆有 20 家分馆。在两个观察周之间，12 家试行周末延时开放，全部 12 家的周末入馆次数均增加。另 8 家中有 3 家增加。延时组中，3 家的全周入馆次数增加，9 家未增加。分时统计可以区分原开放时段和新增时段，没有个人追踪记录。

**原稿**　“开放时间调整及入馆情况分析。我们进一步分析了各馆的变化。延时组周末入馆次数增加的有 12 家，另一组有 3 家，延时组有 9 家全周未增加。综上，延时开放吸引了更多读者。随后又分析了分时数据。”

**可用标题**　延时开放的分馆周末入馆次数均增加

**正文**　“与前一个观察周相比，12 家延时开放的分馆周末入馆次数均增加，另 8 家中有 3 家增加。在延时组，只有 3 家的全周入馆次数也增加。”

**下一段可以这样开头**　“为确定增量出现在哪些时段，我们分别查看了原开放时段与新增时段的入馆记录。”

若关心增加是否延续到全周，末句也可写“延时组 12 家中有 9 家的全周入馆次数未增加。”两个版本任选其一，均已区分时间范围。现有材料不能证明读者人数增加，也不能证明同一批人改变了到访时间。若资料没有分时记录，省去下一段的预告。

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
