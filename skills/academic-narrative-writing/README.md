# academic-narrative-writing

当前版本为 v2.1.1，适用于中英文 Article 全篇、图表与补充材料。完整规范见 [style-charter.md](references/style-charter.md)。

## 安装与使用

将整个 `academic-narrative-writing` 目录放入客户端实际支持的用户级 Skill 目录。已有同名目录时先备份并比较，保留自己的修改。重新发现 Skill 后，显式选择 `$academic-narrative-writing`，确认读取本包入口与完整章程。

其他 Agent 应使用其实际支持的技能发现或指令加载方式，保持相对引用完整。不支持 Skill 格式时，可将入口与所需引用作为手动指令上下文。

本包由 Markdown 写作指令、示例和 YAML 元数据组成，没有可执行脚本或包级第三方运行依赖。文献核查、文档生成等任务按需使用所在环境的工具。

在此目录运行 `shasum -a 256 -c SHA256SUMS.txt` 可核对文件完整性。使用 [验收案例](tests/acceptance-cases.md) 检查编辑判断；格式检查与行为测试分别记录。

标准名称与调用策略保持不变，显示名称为 Academic Narrative Writing v2.1.1。若要回退，恢复备份的整个同名目录并重新校验，避免混用两个版本的参考文件。本包采用 CC BY 4.0，署名为 MinorLiu1205；见 LICENSE 与 ATTRIBUTION.md。
