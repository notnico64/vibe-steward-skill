# Multi-Agent Lifecycle

[English README](README.md)

**换个对话继续写代码，不用从头讲一遍项目。**

Multi-Agent Lifecycle 是一个给编程 Agent 用的 Skill。它把接手项目需要的信息写成 Markdown，和代码放在一起。无论是中途换模型、隔几周再回来，还是把工作交给同事，接手的人都可以直接看仓库，不用翻聊天记录。

这里的「多 Agent」通常指**先后接手**。这个 Skill 帮助 Agent 写清楚交接内容，再对照代码核实。它不会启动或调度其他 Agent。

## 一份交接能告诉你什么？

周一打开项目，看到上周只留了一句「CSV 导出已修复」。现在能发版了吗？换成下面这几行，就容易判断多了：

> **改了什么：** 导出 CSV 时，含逗号的字段现在会用双引号包起来。
>
> **验证过什么：** 本地 12 个导出测试全部通过，包括新增的 `Paris, France` 用例。
>
> **还有什么不确定：** 没测过字段里带换行的情况。尚未部署。
>
> **下一步：** 发版前，用一条分成两行的地址做测试，确认导出再读回后内容不变。

完整的交接还会记录 Git 版本和未提交的文件，方便你核对手头的代码和交接时是否一致。

## 项目里怎么用？

这个仓库本身就是一个例子。不装 Skill 也能直接看：

| 想知道什么 | 从哪里看 |
| --- | --- |
| 现在能做什么，还有哪些限制？ | [当前状态](docs/CURRENT_STATE.md) |
| 上次做到哪一步了？ | [最新交接](handoff/CURRENT_HANDOFF.md) |
| 当初为什么这么做？ | [决策记录](docs/DECISIONS.md) |
| 接下来计划做什么？ | [路线图](docs/ROADMAP.md) |

每次交接时，Agent 都会为下一位接手者重写交接，旧的调查过程则放进[历史档案](docs/history/)。需要时能查到细节，平时不用从头读。只修一个小问题，也不必建齐整套文档。

## 试一试

如果你的客户端支持 Skill，导入 [Skill 目录](skills/multi-agent-lifecycle/) 即可，不用导入整个仓库。也可以直接阅读[使用说明](skills/multi-agent-lifecycle/SKILL.md)。

启用 Skill 后，在一次工作结束时试着说：

> 用 Multi-Agent Lifecycle 给没看过这段对话的人写一份交接。说清楚测了什么、还有哪些不确定的地方，以及接手后第一件该做的事。

然后在同一个仓库里新开一个对话：

> 读一下当前状态和最新交接，对照 Git 和相关代码核实。先别改文件，告诉我交接后又发生了哪些变化，你准备从哪里接着做。

## 检查交接文档

配套的 Python 检查脚本还在开发初期。它们能提示失效链接、缺失的证据引用和前后矛盾的测试计数，但不能替你判断软件是否正常运行。

用 Python 3.9+ 在仓库根目录运行以下只读命令，可以检查本仓库的文档：

```bash
python3 skills/multi-agent-lifecycle/scripts/check_memory.py . --profile standard --roadmap --links --strict
python3 skills/multi-agent-lifecycle/scripts/check_handoff.py . --strict
```
