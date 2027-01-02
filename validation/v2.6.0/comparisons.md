# 五组实际对照

来自独立留出题，各段按首次交付原样引入，未按评语修饰。原始[委托](held/tasks.json)、[旧稿](held/base.json)、[新版](held/final.json)、[未提供写作包](held/free.json)和两份[初读](held/read.json)、[对材料复核](held/read2.json)都可核对。顺序在这页已经揭示，亲自盲读前请先使用离线查阅页。

## Q01 两种汇总为何方向相反

**v2.5.0**

Gain in pass probability across stations

For this season, consider drawing one of the six stations with equal probability and then drawing one of its scheduled cycles uniformly. Gain is the new sensor’s probability of meeting the fixed tolerance minus the old sensor’s under this sampling scheme. Both sensors were read on every cycle. At each station, divide the difference in pass counts (new minus old) by the number of scheduled cycles. Average the six differences in pass rates and multiply by 100 to obtain the gain in percentage points.

G = (100/6)(2/10 + 1/10 + 2/20 + 1/20 + 0/40 − 10/100) ≈ +5.83 percentage points.

Giving every cycle equal weight yields 132/200 passes for the new sensor and 136/200 for the old (−2 percentage points). The sign reverses because the only station where the pass rate fell accounts for half the cycles but carries just one sixth of the weight in G.

**v2.6.0**

Station-weighted gain

Consider a station drawn uniformly from the six, followed by a cycle drawn uniformly from that station’s schedule this season. Gain is the new sensor’s probability of meeting the fixed tolerance minus the old sensor’s. Both sensors were read on every scheduled cycle. At station i, let Nᵢ and Oᵢ denote their respective pass counts over nᵢ cycles. Gain in percentage points is G = (100/6) Σᵢ (Nᵢ − Oᵢ)/nᵢ. For 10, 10, 20, 20, 40 and 100 cycles, the station gains were +20, +10, +10, +5, 0 and −10 points, respectively, averaging +5.83 points. Pooling cycles gives 100(132 − 136)/200 = −2 points. This gives the station with the 10-point loss half the weight, compared with one sixth under equal station weighting.

**读后判断**　旧稿把六个分数直接展开。新版给出通式，适合把计算用于其他站点，但要来回配对两列数。两名评阅者都偏爱旧稿。此处宜把实算式放回通式旁。

## Q04 92% 能否用来验收

**v2.5.0**

同批废绳中30根纤维的平均断裂强度为4.6 cN/dtex（干态，标距20 mm），是《V7技术页》同牌号新纤维标称均值5.0 cN/dtex（干态，标距10 mm）的92%。标距不同且无使用前样品，强度保留率未知。干态均值也无法判定是否符合《厂内再用规程》第4条（湿态20 mm标距下30根中至少27根达4.2 cN/dtex）。

**v2.6.0**

同批废绳的30根纤维平均断裂强度为4.6 cN/dtex（干态，标距20 mm），相当于《V7技术页》同牌号新纤维干态标称均值（10 mm，5.0 cN/dtex）的92%。标距不同且无使用前留样，强度保留率未知。《厂内再用规程》第4条要求湿态20 mm标距下30根中至少27根达4.2 cN/dtex，仅凭干态均值无法判定是否达标。

**读后判断**　两版都分清了标称值和原始强度。新版让湿态的逐根门槛独立成句，读者能看出缺的是逐根湿测。若像旧稿那样对称标出两个标距会更利落。

## Q05 讨论中最容易记住的一句话

**v2.5.0**

In the 28-day replay at one depot, the optimizer filled 91% of logged requests and the published rule 85%. Both policies began each day with the same stock and saw requests only as they arrived. Yet the simulator credited each policy with every recorded return, even after it had denied the corresponding rental. The six-point advantage could therefore change in service, where rentals determine which bikes can return. Even a replay linking returns to rentals would miss people who turned away when the screen read “empty”, since the kiosk logged requests only while it displayed “available”. To test whether a switch would reduce turnaways, we propose a field trial randomly assigning comparable operating days to the two policies. We would track actual rentals and returns and ask arriving visitors about their intent to rent before they see the screen. We could then compare the proportion of all intending riders who leave without a bike after seeing “empty” under each policy.

**v2.6.0**

In a 28-day replay at one depot, the optimizer filled 91% of logged requests, compared with 85% for the published rule. Both policies received every recorded return, even after denying the rental that generated it. A bike could thus rejoin the stock without ever having left. Whether the six-point advantage would persist with returns tied to actual rentals is unknown. Even with that correction, the request log would still omit people who walked away when the screen read “empty,” because the kiosk logged requests only while it displayed “available.” A field trial could randomly assign policies to comparable days with matched opening stocks and let actual rentals and returns determine availability. Staff could ask arrivals about rental intent before they see the screen and record why anyone leaves without a bike. We could then compare the proportion of all prospective riders turned away for lack of a bike under each policy.

**读后判断**　新版用一辆从未离库却能归还的车，解释六个百分点为何未必保得住。旧稿最后却更贴近委托，明确数看到空车提示后离开的人。应保留新版的具体解释，收紧观察终点。

## Q06 怎样回应首创性质疑

**v2.5.0**

感谢审稿人指出林等的工作。林等已将同一峰值识别算法用于陶片，原摘要中“首次提出”的说法不成立。我们将在摘要中删去这一表述，改为报告按测点和按陶片划分数据时窑口判别准确率的差异。我们的目标是判别训练时从未见过的陶片来自哪个窑口。按林等的方法随机留出单个测点时，同一陶片的其他测点仍可能进入训练集。林等未公布原始数据。我们用自己的48块陶片（每块12个测点）比较了两种划分方式。两次均采用四折交叉验证，输入、算法和参数相同，准确率均按全部留出测点计算。如正文第3节比较表所示，按测点随机划分时，准确率为93%。将同一陶片的12个测点放在同一折，确保训练时未见过测试陶片，准确率降至76%。这17个百分点的差距说明，就本组材料而言，按测点随机划分会高估算法在新陶片测点上的表现。要回答每块陶片的窑口能否判对，还需按整块陶片评估准确率。

**v2.6.0**

林等确已将同一峰值识别算法用于陶片研究。原摘要中“首次提出用于陶片窑口判别的峰值识别算法”的说法有误，我们将在摘要中撤去这一表述，改述本研究对两种验证方式的比较。按林等的做法随机留出测点时，训练集可能包含同一陶片的其他测点。为检验算法能否判别从未见过的陶片来自哪个窑口，我们在自己的48块陶片上比较了按测点划分和按整片划分的结果。两次四折交叉验证使用了相同的输入、算法和参数。按测点随机划分时，全部留出测点的窑口判别准确率为93%。将每块陶片的12个测点始终放在同一折时，准确率降至76%，相差17个百分点（正文第3节比较表）。只有后一种划分能保证每轮受测的陶片在该轮训练中从未出现。这里的76%仍按全部留出测点计算，整块陶片的判对比例还需按片另计。林等未公开原始数据，这一差值仅反映划分方式在本研究样本上的影响。

**读后判断**　两版都承认先例，均明示摘要尚待改。新版把差值限在本样本的验证比较中，避开把一次差值直接推广成偏高规律。无包稿提出可直接替换的摘要语句，回信更便于执行。

## Q07 60 词内还需要交代什么

**v2.5.0**

Among 80 randomly assigned folders (40 per group), median staff time was 12 minutes with the new repair versus 19 with standard repair. Within 90 days, 2/30 inspected folders in the new group and 2/40 controls needed repeat repair. With ten folders in the new group on loan, its rate could be 5%–30% versus 5% for controls.

**v2.6.0**

Median staff time was 7 minutes shorter with the new repair (12 versus 19 minutes for standard repair, 40 folders randomized per group). Within 90 days, 2/30 versus 2/40 inspected folders needed repeat repair. With ten folders on loan and unchecked, the new group’s rate could match or exceed the standard rate (5%–30% versus 5%).

**读后判断**　新版直接算出节省的七分钟，旧稿清楚说明十件外借都在新组。压缩时可同时做到。

## 读者意见出来后怎样复改

以下为另拟的编辑稿，没有算进两次评阅。

- Q01 在计算处单列 G = (100/6)(2/10 + 1/10 + 2/20 + 1/20 + 0/40 − 10/100) ≈ 5.83 percentage points。
- Q02 收尾拆开两步。“存活数只相差一株，尚不足以判断覆盖能否提高成活率。即便存活有改善，这次试验也不能把它单独归因于保水。”
- Q03 借阅和实际阅读不同，末句宜用 “The ledger establishes borrowing by residents of at least seven villages but leaves open whether residents of the other five also borrowed books.” 仍保留前文的学校账户遗漏。
- Q05 结尾可改成 “Before arrivals see the display, staff could record who intends to rent a bike. Under each policy, we could then measure the proportion of these visitors who see ‘empty’ and leave without a bike.” 比较两种政策下该事件的发生比例，不能据此识别同一人在另一政策下会怎样。
- Q06 拟替换原摘要的句子可为“在同一批陶片上，按整片划分训练与测试数据时，留出测点的窑口判别准确率为 76%，比按测点划分低 17 个百分点。”
- Q07 “Median staff time was 7 minutes shorter with the new repair (12 versus 19 minutes, 40 folders randomized per group). At 90 days, 2/30 inspected new and 2/40 standard repairs needed repeating. Ten new-group folders were on loan, so repeat rates could range from 5% to 30% for new repairs versus 5% for standard repairs.”
- Q08 三稿均只改开放的一句。没有理由因偏好再动整段。
- Q09 可按面板先介绍带宽和起点颜色，再跟着双向各 22 人读到右图的份额抵消。
- Q10 评定记录分散在末段，需要来回比对。可将每条结果移到相应口述旁。比如 “Bo recalled smoothing the step while the tutor watched. The tutor accepted the piece and noted no mark. The assessment sheet alone would give no indication of the work Bo described.” 不把在场顺序升级成动机证据。
