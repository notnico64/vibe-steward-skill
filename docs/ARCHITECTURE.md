# 项目与 Skill 架构

项目根目录管理开发、决策、验收与交接。`skills/multi-agent-lifecycle/` 下是独立的可分发目录。下文路径相对该目录。

| 入口 | 责任 | 使用时机 |
|---|---|---|
| `SKILL.md`、`agents/openai.yaml` | 可发现的名称、简短路由、交接要求和显示信息 | 匹配任务时 |
| `references/document-model.md`、`scripts/bootstrap_project.py` | 项目记忆分层，预览及补充缺失文档 | 初始化、既有项目改造 |
| `references/maintenance.md`、`scripts/check_memory.py` | 文档膨胀提示、归档和链接检查 | 交接、阶段结束、移动文档 |
| `references/verification.md`、`scripts/check_evidence.py` | 验收方法、范围、可核对引用和结构性矛盾 | 复核验收声明 |
| `scripts/check_handoff.py`、`references/git-checkpoints.md` | 复用证据检查，另核对交接字段与 Git 状态 | 正式交接 |
| `references/server-projects.md` | 运行状态、兼容、回退及变更权限 | 涉及服务端、部署或协议时 |
| `references/coordination.md` | 授权边界、单一整合人、异常恢复 | 显式授权协作时，不负责启动 Agent |
| `references/extensions.md` | 通用模块准入规则 | 修改 Skill 自身时 |

## 核心边界

1. **静态模块表**。触发条件、资源、可验证结果集中在入口。具体流程放引用文件，确定性操作放本地脚本。项目元数据不得动态导入或执行插件。
2. **模型无关**。只规定职责、权限、可用能力和证据；运行时解决具体模型选择。不可用时说明原因，禁止擅自换模型。每一轮只有一个人或 Agent 汇总项目记忆。
3. **项目自有事实**。业务规则、特定接口、产品名、价格、机密和环境路径不写入通用模块。项目自己的操作规则在没有 Skill 时仍应可理解。
4. **渐进检查**。普通任务可以只写一行验证摘要。复杂验收使用结构化块。只读检查器不执行报告中的命令，不把引用存在当成测试成功。历史归档必须检查引用、保留当前风险和回退依据。
5. **兼容**。保留 `minimal`、`standard`、`server`、`client-server` 及原有文件路径。项目规模不等于任务复杂度。新模板不自动覆盖旧 `AGENTS.md`。脚本的 0 表示无结构错误，严格模式还要求无复核提示；不代表所有验证均已实施。

旧版初始化器与检查器已复制，新验收脚本为开发草稿。模块的实际完成程度以[当前状态](CURRENT_STATE.md)为准。
