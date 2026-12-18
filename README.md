# Multi-Agent Lifecycle

专门开发 `multi-agent-lifecycle` 的项目。主要场景是不同时间、不同模型依次接手同一项目，不要求多名 Agent 同时在线。接手者应能仅凭项目文件判断：做了什么、如何验证、有哪些风险、下一步是什么。

- **开发本项目**：先读 [工作约定](AGENTS.md)、[当前状态](docs/CURRENT_STATE.md) 和[当前交接](handoff/CURRENT_HANDOFF.md)。
- **查看 Skill**：[入口](skills/multi-agent-lifecycle/SKILL.md) 与[架构](docs/ARCHITECTURE.md)。只有 `skills/multi-agent-lifecycle/` 是可分发的 Skill 源码。项目根目录不是安装目录。
- **了解取舍**：[目标](docs/PRODUCT_GOALS.md)、[决策](docs/DECISIONS.md)、[路线图](docs/ROADMAP.md)、[提案](docs/CHANGE_PROPOSALS.md)和[讨论沿革](docs/history/2026-12-18-design.md)。

从本项目根目录运行本地只读检查（Python 3.9+）：

```bash
python3 skills/multi-agent-lifecycle/scripts/check_memory.py . --profile standard --roadmap --links --strict
python3 skills/multi-agent-lifecycle/scripts/check_handoff.py . --strict
```

检查文档结构不等于验证产品行为。源码更名也不等于本机 Skill 已切换。没有安装、推送或部署步骤会自动运行。
