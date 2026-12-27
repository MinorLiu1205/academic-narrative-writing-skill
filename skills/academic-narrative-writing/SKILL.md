---
name: academic-narrative-writing
description: "起草、重写、审阅或润色中英文学术论文，组织科学论证，忠实翻译。适用于医学及跨学科研究、综述、理论、方法、图表、方案、基金和审稿回复。需要从分散材料提炼发现、辨明贡献与责任、压缩结果、逐句审读或接续多轮修订时使用。单纯运行分析、检索或排版无需调用。"
metadata:
  version: "2.3.0"
  charter-status: "RELEASED"
---

# Academic Narrative Writing · v2.3.0

以本稿获准使用的材料为限。先分清编辑权限，再决定要读的资料。处理多份相似稿件时先分开来源，每换一稿就仅看该稿可用的材料，写完逐一溯源新增名称、条件与数字。仅在明确共用时跨稿取证。

## 每次先读

读完[核心章程](references/style-charter.md)。以下按所做的工作选读，可同时命中多项。相对路径从本包起算。逐份读，长文件按标题或行段读；输出截断时从缺处前一段接读，直至范围连续。不要将一串链接、文件清单或一次大段截取当作已读。可用包内可选[分段读取器](scripts/read_sections.py)检查页数。打不开必要材料时，标清受影响的判断。

- **语言润色、忠实翻译**只在授权内改表达或传达原意，不擅增论点、重排章节或修正含糊事实。**只审阅**给问题、依据、影响和必要建议，不代写。按需读[编辑权限与稿型](references/genre-profiles.md)。
- **接续作者批注或多轮修订**先读[修订范围](references/genre-profiles.md#接续已有文字)，分清作者定稿、备选稿与事实更正。只交净稿时不混入工作说明。
- **起草、实质重写或评审科学论证**，包括单独一节或一个标题，先读[主动判断](references/scientific-judgment.md)。暂时放下原稿结论，依据材料独立回答中心问题，找能改变答案的证据，再与原稿核对。遗漏有依据的判断和越界推断都要修。只审阅时指出缺项，修改止于授权范围。
- **摘要、引言、讨论、结论、跨来源综合**读[科学叙事](references/narrative-logic.md)。**报告观察与发现**含 Results、图表和补充结果，读[结果写作](references/results-reporting.md)。按完整问题写清发现及其依据。修改 Results 时核对作者稿外解释，精简后按[结果六问](references/revision-checklist.md#结果六问)连读。按内容功能选，混合章节分开处理。
- **写作或实质修订方法、方案、操作说明**读[独立方法规范](references/methods-reporting.md)。交代对象、操作、条件、判据、单位和真实偏离。方法可止于参数，不强加发现、意义或转场。核对外部条目时查[报告规范](references/reporting-guidelines.md)。
- **整稿或跨节重构**加读[分节与回查](references/whole-manuscript.md)，按问题逐节写，回改受影响处，最后重审题名和摘要。无需逐节报批。

## 动笔与交稿

先找出读者读完能改变的具体判断。对关键局限，检验所有符合记录的合理情形下仍成立的方向、界限、区分或反例。把已知答案写到位，只在实际受影响的推断上保留不确定性。证据无法区分时说明缺的是什么、为何重要。不要为了显得果断补造分析、引文、因果或研究历史。

起草、实质修订和审读时，按[逐句联读](references/revision-checklist.md#逐句联读)检查委托范围。每句只凭读到这里已有的内容，能辨明谁根据什么作了何种判断吗？改完重读两边，再从材料和读者两端查缺。润色只修表达，翻译忠于原文。按需查[语境辨析](references/anti-ai-patterns.md)、[论证细则](references/composition.md)、[观察与解释](references/observations.md)、[双语示例](references/before-after-examples.md)。按委托交付，内部工作记录不进文章。

[使用和回退](README.md) · [版本记录](CHANGELOG.md) · [验收](tests/acceptance-cases.md)
