# academic-narrative-writing

当前版本为 v2.1.5，适用于中英文 Article 全篇、图表与补充材料。完整规范见 [style-charter.md](references/style-charter.md)。

## 安装与使用

将整个 `academic-narrative-writing` 目录放入客户端实际支持的用户级 Skill 目录。已有同名目录时先备份并比较，保留自己的修改。重新发现 Skill 后，显式选择 `$academic-narrative-writing`，确认已加载本包入口和正确版本。整体写作读完整章程，局部任务按需读对应专题。

其他 Agent 应使用其实际支持的技能发现或指令加载方式，保持相对引用完整。不支持 Skill 格式时，可将入口与所需引用作为手动指令上下文。

本包由 Markdown 写作指令、示例和 YAML 元数据组成，没有可执行脚本或包级第三方运行依赖。文献核查、文档生成等任务按需使用所在环境的工具。

在此目录运行 `shasum -a 256 -c SHA256SUMS.txt` 可核对文件完整性。可将[虚构题目](tests/writing-prompts.md)单独提供给写作模型，完成后再按[验收案例](tests/acceptance-cases.md)的相应编号判断。格式检查与行为测试分别记录。

本版包括 96 题。[试写与复核记录](https://github.com/MinorLiu1205/academic-narrative-writing-skill/blob/v2.1.5/VALIDATION.md)另存于仓库，安装包不含试写答案。复测最后一题时，先保存第 96 题首稿，再给出 96B 的追加材料。

## 选择正文规则

- 全文起草和获准重构参阅[全文构思与回查](references/whole-manuscript.md)。每写完一个科学问题，回读定义、依据和相关结论，及时修订。
- [语境辨析](references/anti-ai-patterns.md)区分必要限定与遗漏的判断。保留这句话以后，读者是否仍需自己整合已有证据？

- 写设计、实施、方案或补充流程时参阅[方法写作](references/methods-reporting.md)。若需要确认医学报告条目，再查[适用规范](references/reporting-guidelines.md)。
- 报告观察时参阅[结果写作](references/results-reporting.md)。提出问题和讨论解释时参阅[论证与段落](references/narrative-logic.md)。混合章节按句段功能切换。
- [章节职责](references/genre-profiles.md)和[编辑示例](references/before-after-examples.md)可用于核对信息位置与中英文表达。按请求控制修改幅度，不因加载整套材料而扩大任务。

标准名称与调用策略保持不变，显示名称为 Academic Narrative Writing v2.1.5。若要回退，恢复备份的整个同名目录并重新校验，避免混用两个版本的参考文件。本包采用 CC BY 4.0，署名为 MinorLiu1205；见 LICENSE 与 ATTRIBUTION.md。
