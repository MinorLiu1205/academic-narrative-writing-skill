## 97 / R7139

### 引言末段

窄栏排版时，排字工有时用行末连字符把一个词分排在两行[4]。如果分词程序将跨行的两个词段分别计数，就可能漏计目标词，同时增加计入分母的总词数。宽窄栏的词频比较在多大程度上受跨行断词处理方式的影响？我们以八期报纸为样本，比较合并跨行词段前后目标词在宽栏和窄栏中的词频差异。

### 方法

在讨论处理办法时，语言模型建议将行末带连字符的词段一律与下一行的首个词段合并。我们为合并设置了条件。去掉行末连字符后，只有拼成的词在同一期报纸的其他位置也有完整连写的实例，才合并这两个词段。研究助理将这一规则编写成脚本，处理了八期报纸的文本。合并前后，我们均将宽栏和窄栏分开统计，用目标词的出现次数除以相应文本的总词数，再乘以一万。

### 结果

合并词段后，目标词在窄栏中的频次由每万词14次增至21次，在宽栏中由每万词19次增至20次。窄栏的频次从每万词比宽栏少5次变为多1次。由于缺少经人工校对的词频表，无法判断哪种计数更接近实际词频。

## 97 / R3591

### 引言末段

窄栏排版时，排字工有时用行末连字符将一个词分排在两行[4]。分词程序若将两个词段分别计数，便会漏计原词。窄栏一旦比宽栏漏计得多，即使两者用词频率相同，窄栏的统计值也可能偏低。本文以八期报纸为材料，借助同一期中完整连写的词例识别跨行断词，考察拼接这些词段前后，宽栏和窄栏中目标词的词频高低次序是否一致。

### 方法

语言模型建议将所有以连字符结尾的行末词段与下一行的首个词段拼接。我们在此基础上增加了一个条件，只有拼成的词在同一期报纸中另有完整连写的实例，才将两个词段合并计为一个词。研究助理将这条规则编成脚本，处理八期报纸的文本，分别重算宽栏和窄栏的词频。处理前后均按每万词中目标词的出现次数进行比较。

### 结果

拼接前，目标词在窄栏中每万词出现14次，比宽栏的19次少5次。拼接后，窄栏增至21次，宽栏增至20次，窄栏反而多出1次。由于没有经人工校对的词频表，尚无法判断哪种计数更接近原报的实际用词频次。

## 97 / R3586

### 引言末段

文献[4]记载，窄栏排版时，排字工有时用行末连字符将一个词分排在两行。分词程序若把两段各计为一词，既会漏计原词，也会增加总词数。当这类断词在宽栏和窄栏中出现的频率不同时，排版差异就可能被误读为用词差异。本文以同一期报纸中完整连写的词形为依据，判断哪些跨行词段应合并计数，考察这一处理如何影响宽窄栏之间的词频比较。

### 方法

语言模型建议将行末带连字符的词段一律与下一行的首个词段相接。我们增加了对同一期报纸的核查，只有拼成的词在该期其他位置至少完整连写过一次，才将两段计为一词。研究助理将这条规则编成脚本，用它处理了八期报纸的文本，分别重算目标词在宽栏和窄栏中每万词的出现次数。

### 结果

合并符合条件的跨行词段后，目标词在窄栏中的频次由每万词14次增至21次，在宽栏中由每万词19次增至20次。窄栏原比宽栏每万词少5次，重算后反多1次。由于没有人工校对的词频表，尚不能判断重算后的词频是否更准确。

## 98 / R8232

The council funded 14 of 100 applications in the first year and 26 of 100 in the second. Funding rates held steady at 30% for travel (6/20 in year 1 and 24/80 in year 2) and 10% for equipment (8/80 and 2/20, respectively). The 12-percentage-point increase in the overall funding rate was fully explained by the rise in the share of travel applications from 20% to 80%.

## 98 / R9497

The council funded 14 of 100 applications in the first year and 26 of 100 in the second. Funding rates were unchanged within categories at 30% for travel (6/20 and 24/80, respectively) and 10% for equipment (8/80 and 2/20). The share of applications in the more successful travel category rose from 20% to 80%, accounting for the entire 12-percentage-point increase in the overall funding rate.

## 98 / R7635

The overall funding rate rose from 14% (14/100) in the first year to 26% (26/100) in the second. In both years, the council funded 30% of travel applications (6/20 in year 1 and 24/80 in year 2) and 10% of equipment applications (8/80 and 2/20, respectively). The entire 12-percentage-point increase reflected the shift toward travel applications, which rose from 20% to 80% of all submissions.

## 99 / R7974

### 结果

早高峰从站点上车到抵达园区，直达班车平均用时32分钟，比沿途停靠的普通班车（24分钟）多8分钟。按站点到园区的公路距离划分，超过15公里的站点全部开行直达班车，15公里及以内的站点全部开行普通班车。

### 讨论

这8分钟的差距不足以支持为缩短通勤时间而取消直达班车。两类班车虽走同一条干道，直达班车服务的站点却都比普通班车的站点远。即使直达能节省同一站点乘客的时间，从远站直达园区也可能比从近站乘普通班车耗时更长。因此，单凭两组用时无法判定直达班车车速更慢。要判断改开普通班车能否节省时间，还需在距园区超过15公里的同一站点，比较早高峰路况相近时直达和沿途停靠两种方式的乘车用时。

## 99 / R8112

### 结果

距园区公路里程超过15公里的站点均开行直达班车，早高峰从上车到抵达园区平均用时32分钟。公路里程不超过15公里的站点均开行沿途停靠的普通班车，平均用时24分钟。直达班车乘客的平均乘车时间长8分钟。

### 讨论

两类班车虽走同一条干道，但直达班车服务的站点都比普通班车服务的站点远。两组站点的距离范围没有重叠，因而无法从这8分钟的差值中区分路程长短和停站方式各自的影响。现有结果不足以支持取消直达班车的建议。要判断改为沿途停靠能否缩短乘车时间，可在同一批远站、相近的早高峰时段比较两种停站方式下的用时。

## 99 / R9859

### 结果

早高峰时，从上车到抵达园区，直达班车平均用时32分钟，比普通班车的24分钟多8分钟。按站点至园区的公路距离，超过15公里的站点全部开行直达班车，15公里及以内的站点全部开行沿途停靠的普通班车。

### 讨论

这8分钟的差距不足以支持取消直达班车。两类班车虽走同一条干道，但园区完全按站点距离安排班车，两个距离范围内都只有一种停靠方式。即使直达班车能为远站乘客节省时间，他们的乘车时间仍可能比近站乘客长。要判断改为沿途停靠能否缩短远站乘客的乘车时间，需在早高峰路况相近时，比较从同一远站直达园区和沿途停靠所需的时间。

## 100 / R2423

Of 180 postmarks, 40 faded marks lacked reference towns. On the remaining 140, the new program read more town names correctly than the old program (108 vs 104), with higher accuracy on clear marks (84/100 vs 72/100) but lower accuracy on faded marks (24/40 vs 32/40).

## 100 / R1301

The new program identified the town correctly on 108 of 140 evaluable postmarks versus 104 for the old program. It performed better on clear marks (84/100 vs 72/100) but worse on faded marks (24/40 vs 32/40). The other 40 faded marks lacked a reference town.

## 100 / R6260

The new program identified the town correctly on more clear postmarks than the old program (84/100 vs 72/100) but on fewer faded ones (24/40 vs 32/40). Overall accuracy was 77.1% (108/140) versus 74.3% (104/140), excluding 40 additional faded postmarks with no reference town.

## 101 / R3692

### 方法

我们原计划在野外录制60段双声道录音。由于接线疏漏，部分录音未录到右声道。为检验缺少右声道信号时分类器能否识别声源类别，我们按方案另取20段类别已知的双声道测试录音，比较分类器对原件和右声道静音副本的判对段数。导出记录显示，首次制作副本时还将采样率从48 kHz降至16 kHz。查看首次分类结果后，我们从同一批原件重新制作副本，仅将右声道静音，保留48 kHz采样率，追加测试。

### 结果

60段野外录音中有12段缺失右声道。在另行测试的20段录音中，分类器对双声道原件判对18段，对右声道静音且采样率降至16 kHz的副本判对13段。两项条件同时改变，无法将判对数减少5段单独归因于右声道静音。事后复测时，分类器在48 kHz下仅凭左声道信号判对17段（85%），比双声道原件少1段。

### 回复审稿人

野外录音中右声道的缺失并非预先安排。我们原计划录制60段双声道录音，其中12段因接线疏漏未录到右声道。预先安排的静音测试使用另外20段声源类别已知的录音。首次导出静音副本时，采样率也从48 kHz降到了16 kHz，超出了预定操作。原件和这批副本分别判对18段和13段，这次比较无法区分静音与降采样各自的影响。看到首次结果后，我们才从同一批原件制作仅将右声道静音的48 kHz副本，判对17段。修订稿的方法和结果分别交代了野外录音缺失的原因、预定测试的执行偏差和事后复测的结果。

## 101 / R7828

### 方法

野外采集计划录制60段双声道录音。因接线疏漏，其中12段未录到右声道。分类测试另用20段声源类别已知的双声道录音，采样率为48 kHz。原方案要求将每段原件与右声道静音的副本配对，比较分类器在两种条件下正确识别声源类别的段数。导出记录显示，制作首批副本时，采样率也从48 kHz降至16 kHz。查看首次分类结果后，我们从原件重新制作了仅将右声道静音、采样率保持在48 kHz的副本，追加了一次比较。

### 结果

分类器在20段原件中判对18段（90%），在右声道静音且降采样至16 kHz的首批副本中判对13段（65%），准确率相差25个百分点。在事后追加的比较中，分类器在保持48 kHz的右声道静音副本中判对17段（85%），比原件少判对1段，准确率低5个百分点。

### 回复审稿人

野外录音中12段右声道缺失是接线疏漏所致。我们预先安排的是在另外20段测试录音的副本中将右声道静音。首批副本还发生了计划外的降采样，因此不能将首次比较中25个百分点的差异单独归因于右声道静音。我们已在方法和结果中说明，保持原采样率的比较是在查看首次结果后追加的。

## 101 / R4642

### 方法

我们计划在野外录制60段双声道录音。因接线疏漏，部分录音未录到右声道。为检验缺少右声道信号时分类器能否识别声源类别，我们另用20段类别已知、采样率为48 kHz的双声道录音进行测试。按方案，每段录音均应制作一份仅将右声道静音的副本，分别将分类器对原件和副本的判定与已知类别核对。导出记录显示，制作首批副本时还将采样率降至16 kHz。查看首次分类结果后，我们从同一批原件重新制作了仅将右声道静音的48 kHz副本，补做了测试。

### 结果

60段野外录音中有12段未录到右声道。在另行测试的20段录音中，分类器判对了18段原件和13段首批副本。首批副本同时经过右声道静音和降采样，无法从这5段的差距中分辨静音的单独影响。事后补测时，采样率保持在48 kHz，仅将右声道静音，分类器仍正确识别了17段录音的声源类别，比原件少判对1段，比16 kHz静音副本多判对4段。

### 回复审稿人

野外录音的右声道缺失是意外。原计划60段均录制双声道，因接线疏漏，其中12段未录到右声道。预先安排的是在另外20段类别已知的测试录音中将副本的右声道静音。我们在方法和结果中分别说明了这两种情况，并补充了首次测试偏离方案的经过。首批副本的采样率还从48 kHz降至16 kHz，分类器判对13段，原件判对18段，两者相差5段，不能单独归因于静音。看到这一结果后，我们才从同一批原件制作仅将右声道静音的48 kHz副本，补测判对17段，比原件少1段。

## 102 / R6280

### 3.1 Gate closure duration at 40 railway crossings

The field team timed one closure per crossing. At 16 of the 40 crossings (40%), the gates stayed down for more than five minutes.

### 3.2 Queue extent during closures captured on video

The only queue data came from video of 10 of the 16 closures lasting more than five minutes. At seven of these 10 crossings (70%), the queue extended past the next junction.

## 102 / R7679

### 3.1 Gates stayed down for over five minutes in 40% of observed closures

The field team timed one closure at each of 40 railway crossings. At 16 crossings, the gates stayed down for more than five minutes.

### 3.2 Queues extended past the next junction in most long closures captured on video

Video, the only source of queue data, covered 10 of the 16 long closures. Queues extended past the next junction in seven of those 10. Queue lengths were unknown for the six long closures without footage.

## 102 / R5597

### 3.1 Two in five observed closures lasted more than five minutes

The field team timed one closure at each of 40 railway crossings. The gates stayed down for more than five minutes at 16 of them.

### 3.2 Queues extended past the next junction in most long closures captured on video

Video, the only source of queue data, covered 10 of the 16 closures lasting more than five minutes. Queues extended past the next junction in seven of those 10. No queue data were available for the other six long closures or for any closure lasting five minutes or less.

## 103 / R5370

### 方法

我们从市档案馆收集了84张港口照片。为使各机位在分析中权重相同，我们从62个机位各选取一张照片。两位研究者独立判定拍摄方向。

### 结果

按全部照片统计，朝海的照片占半数以上（46/84，54.8%）。每个机位只计一张时，入选照片中朝海的比例降至半数以下（25/62，40.3%）。由两组计数相减可知，未入选的22张照片中有21张朝海（95.5%）。

### 给作者的核对意见

请查对拍摄日期或原始选片记录，确认每个机位是否都选了拍摄时间最早的一张。现有清单只能核实每个机位入选一张，无法核实选片顺序。同一机位若有不同朝向的照片，选片规则就会影响统计结果。仅凭上述比例差异，尚不能判定摄影者偏爱海景。

## 103 / R9505

### 方法

我们从市档案馆收集了84张港口照片。为避免重复取景的机位在分析中占更大比重，每个机位只选一张，共保留了62张。两位研究者独立判定拍摄方向。

### 结果

全部84张照片中，朝海的有46张（54.8%），超过半数。每个机位只计一张时，入选的62张照片中有25张（40.3%）朝海，不足半数。因机位重复而未入选的22张照片中，有21张朝海。

### 给作者的核对意见

请对照原始拍摄日期和选片记录，核实同一机位有多张照片时是否确实选取了拍摄时间最早的一张。现有清单能确认每个机位恰选一张，但未列拍摄日期或选择顺序，仅凭回忆尚不能确定选片依据。

## 103 / R1809

### 方法

我们从市档案馆收集了84张港口照片。为使各机位在分析中占相同比重，每个机位仅保留一张照片，共62张。两位研究者独立判定拍摄方向。

### 结果

全部84张照片中，朝海的有46张，超过半数（54.8%）。每个机位只计一张时，入选的62张中有25张朝海（40.3%），不足半数。从全部照片中扣除入选照片可知，重复取景的机位另有22张照片未入选，其中21张朝海。

### 给作者的核对意见

请核对有多张照片的机位是否都选取了拍摄时间最早的一张。选片清单可以确认每个机位各选一张，但未列拍摄日期或选择顺序，需查原始日期记录与入选照片是否相符。
