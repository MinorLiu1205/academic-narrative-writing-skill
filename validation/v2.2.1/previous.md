## 97

### 引言末段

窄栏排版时，排字工有时用行末连字符将一个词分排在两行[4]。分词程序若将两个词段分别计数，便会漏计原词。窄栏一旦比宽栏漏计得多，即使两者用词频率相同，窄栏的统计值也可能偏低。本文以八期报纸为材料，借助同一期中完整连写的词例识别跨行断词，考察拼接这些词段前后，宽栏和窄栏中目标词的词频高低次序是否一致。

### 方法

语言模型建议将所有以连字符结尾的行末词段与下一行的首个词段拼接。我们在此基础上增加了一个条件，只有拼成的词在同一期报纸中另有完整连写的实例，才将两个词段合并计为一个词。研究助理将这条规则编成脚本，处理八期报纸的文本，分别重算宽栏和窄栏的词频。处理前后均按每万词中目标词的出现次数进行比较。

### 结果

拼接前，目标词在窄栏中每万词出现14次，比宽栏的19次少5次。拼接后，窄栏增至21次，宽栏增至20次，窄栏反而多出1次。由于没有经人工校对的词频表，尚无法判断哪种计数更接近原报的实际用词频次。

## 98

The council funded 14 of 100 applications in the first year and 26 of 100 in the second. Funding rates were unchanged within categories at 30% for travel (6/20 and 24/80, respectively) and 10% for equipment (8/80 and 2/20). The share of applications in the more successful travel category rose from 20% to 80%, accounting for the entire 12-percentage-point increase in the overall funding rate.

## 99

### 结果

早高峰时，从上车到抵达园区，直达班车平均用时32分钟，比普通班车的24分钟多8分钟。按站点至园区的公路距离，超过15公里的站点全部开行直达班车，15公里及以内的站点全部开行沿途停靠的普通班车。

### 讨论

这8分钟的差距不足以支持取消直达班车。两类班车虽走同一条干道，但园区完全按站点距离安排班车，两个距离范围内都只有一种停靠方式。即使直达班车能为远站乘客节省时间，他们的乘车时间仍可能比近站乘客长。要判断改为沿途停靠能否缩短远站乘客的乘车时间，需在早高峰路况相近时，比较从同一远站直达园区和沿途停靠所需的时间。

## 100

The new program identified the town correctly on 108 of 140 evaluable postmarks versus 104 for the old program. It performed better on clear marks (84/100 vs 72/100) but worse on faded marks (24/40 vs 32/40). The other 40 faded marks lacked a reference town.

## 101

### 方法

我们原计划在野外录制60段双声道录音。由于接线疏漏，部分录音未录到右声道。为检验缺少右声道信号时分类器能否识别声源类别，我们按方案另取20段类别已知的双声道测试录音，比较分类器对原件和右声道静音副本的判对段数。导出记录显示，首次制作副本时还将采样率从48 kHz降至16 kHz。查看首次分类结果后，我们从同一批原件重新制作副本，仅将右声道静音，保留48 kHz采样率，追加测试。

### 结果

60段野外录音中有12段缺失右声道。在另行测试的20段录音中，分类器对双声道原件判对18段，对右声道静音且采样率降至16 kHz的副本判对13段。两项条件同时改变，无法将判对数减少5段单独归因于右声道静音。事后复测时，分类器在48 kHz下仅凭左声道信号判对17段（85%），比双声道原件少1段。

### 回复审稿人

野外录音中右声道的缺失并非预先安排。我们原计划录制60段双声道录音，其中12段因接线疏漏未录到右声道。预先安排的静音测试使用另外20段声源类别已知的录音。首次导出静音副本时，采样率也从48 kHz降到了16 kHz，超出了预定操作。原件和这批副本分别判对18段和13段，这次比较无法区分静音与降采样各自的影响。看到首次结果后，我们才从同一批原件制作仅将右声道静音的48 kHz副本，判对17段。修订稿的方法和结果分别交代了野外录音缺失的原因、预定测试的执行偏差和事后复测的结果。

## 102

### 3.1 Gates stayed down for over five minutes in 40% of observed closures

The field team timed one closure at each of 40 railway crossings. At 16 crossings, the gates stayed down for more than five minutes.

### 3.2 Queues extended past the next junction in most long closures captured on video

Video, the only source of queue data, covered 10 of the 16 long closures. Queues extended past the next junction in seven of those 10. Queue lengths were unknown for the six long closures without footage.

## 103

### 方法

我们从市档案馆收集了84张港口照片。为使各机位在分析中占相同比重，每个机位仅保留一张照片，共62张。两位研究者独立判定拍摄方向。

### 结果

全部84张照片中，朝海的有46张，超过半数（54.8%）。每个机位只计一张时，入选的62张中有25张朝海（40.3%），不足半数。从全部照片中扣除入选照片可知，重复取景的机位另有22张照片未入选，其中21张朝海。

### 给作者的核对意见

请核对有多张照片的机位是否都选取了拍摄时间最早的一张。选片清单可以确认每个机位各选一张，但未列拍摄日期或选择顺序，需查原始日期记录与入选照片是否相符。
