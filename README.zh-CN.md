# Vibe Steward Skill

[English README](README.md)

**用 AI 做出第一版之后，也能把软件长期维护下去。**

Vibe Steward Skill 帮助不写代码的人用 AI 长期维护软件。你决定产品该做什么，AI 负责记录改了什么、验证了什么，以及还有哪些事需要你决定。

## 「现在可以让家里人用了吗？」

你让 AI 给家庭相册加了上传功能。一周后，你换了个 AI 工具。不用翻上次的聊天记录，可以请它核对项目后，先给个简短的答复。比如：

> **还不行。** 在测试电脑上成功上传过一张照片。手机端还没试过，家里人打开的网站也还是旧版。
>
> **下一步：** 用手机在测试网站上传一张照片，看看它有没有出现在正确的相册里。确认后，再决定要不要更新正式网站。

**现在能用：** Skill 引导 AI 把交接记录以 Markdown 文档的形式和代码放在一起。下一位 AI 接手时，对照代码和版本记录核实。换工具或隔几个月再回来，也不用移交聊天记录。

## 这个仓库维护什么？

本仓库维护可独立使用的 Skill。**Vibe Steward** 这个名字留给未来的 Agent 主项目。使用 Skill 不需要安装该 Agent、Pi 或额外的数据库。

## 和其他工作流有什么不同？

| 工作流 | 最关注的问题 |
| --- | --- |
| [Planning with Files](https://github.com/OthmanAdi/planning-with-files) | 任务做到哪了？之前发现了什么？ |
| [Superpowers](https://github.com/obra/superpowers) | 怎么设计、开发、测试和审查这次改动？ |
| **Vibe Steward Skill** | 用户现在能用什么？还有什么没核实？哪些事要我决定？ |

三者都会留下计划或记录。Vibe Steward Skill 关心的是，换了几轮 AI 以后，负责产品的人能否看懂项目现状并继续做决定。详见[功能定义与三方对比](docs/PRODUCT_GOALS.md)和[同类工作流调研](docs/COMPETITIVE_RESEARCH.md)。

## 项目里怎么用？

这个仓库本身就是一个例子。不装 Skill 也能直接看：

| 想知道什么 | 从哪里看 |
| --- | --- |
| 现在能做什么，还有哪些限制？ | [当前状态](docs/CURRENT_STATE.md) |
| 上次做到哪一步了？ | [最新交接](handoff/CURRENT_HANDOFF.md) |
| 当初为什么这么做？ | [决策记录](docs/DECISIONS.md) |
| 接下来计划做什么？ | [路线图](docs/ROADMAP.md) |

每次交接时，Agent 都会为下一位接手者重写交接。把当前结论、风险和下一步留在入口，需要细节时再查[实施计划](docs/ROADMAP.md)或[调研专题](docs/COMPETITIVE_RESEARCH.md)。仍然适用的资料不因篇幅长就移入[历史档案](docs/history/)。小项目用现有章节就够了，不必另建目录。

## 试一试

如果你的客户端支持 Skill，只需导入 [Skill 目录](skills/vibe-steward-skill/)。在客户端里查找 **Vibe Steward Skill**（`vibe-steward-skill`）。也可以直接阅读[使用说明](skills/vibe-steward-skill/SKILL.md)。

启用 Skill 后，在一次工作结束时试着说：

> 用 $vibe-steward-skill 更新交接。保留我确认的范围和明确不做的事，区分测过和没测过的内容。给我一句能贴到下个会话的启动语，不要提交或推送。

然后在同一个仓库里新开一个对话：

> 读一下当前状态和最新交接，对照 Git 和相关代码核实。先别改文件，告诉我交接后又发生了哪些变化，你准备从哪里接着做。

只想咨询时说「只读，直接在这里回答」。没有写入权限时，交接内容可以直接复制。旧项目若曾规定自动提交，先核对原约定；新版模板不会覆盖已有规则。

## 检查交接文档

配套的 Python 检查脚本还在开发初期。它们能提示失效链接、缺失的证据引用和前后矛盾的测试计数，但不能替你判断软件是否正常运行。

[长度检查](skills/vibe-steward-skill/references/maintenance.md)只提醒复核入口文档，不限制专题篇幅。下方的严格模式会因复核提醒而返回失败，但不会自动删改文件。

用 Python 3.9+ 在仓库根目录运行以下只读命令，可以检查本仓库的文档：

```bash
python3 skills/vibe-steward-skill/scripts/check_memory.py . --profile standard --roadmap --links --strict
python3 skills/vibe-steward-skill/scripts/check_handoff.py . --strict
```
