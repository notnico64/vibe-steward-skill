# Vibe Steward Skill · 工作流对照

2026-12-18 · 比较的是公开说明，不是产品实测或排名。完整对照方法见[六种工作流的场景评估](research/DIRECT.md)。

## 为什么保留一个独立 Skill？

一个人用不同 AI 维护同一项目时，最难找回的往往是「当时为什么这样选」「哪些还没同意」「演示是哪一版」。先用项目文件解决这些问题，不要求更换已有开发工具。

| 主要需求 | 可参考的做法 | 与本 Skill 配合时 |
| --- | --- | --- |
| 记住任务进度 | [Planning with Files](https://github.com/OthmanAdi/planning-with-files) 将计划、发现、进展写入文件 | 引用已有任务和测试记录，不重复建表 |
| 设计到开发的过程 | [Superpowers](https://github.com/obra/superpowers) 提供需求澄清、设计、实施与审查工作流 | 把已批准的范围与最终验证结果交给下一位接手者 |
| 为不同经验的用户解释 | [Throughstone](https://github.com/mherschberg/Throughstone) 区分经验和解释详略 | 用户可以只听结论，关键限制仍应保留 |
| 理解决定什么时候失效 | [Keel](https://github.com/EdytaKucharska/keel) 记录选择、假设及重新考虑条件 | 前提变化时复核决定，不从过去的同意推断本次授权 |
| 长期项目记忆 | [Project Memory Skill](https://github.com/Alirazanaq/project-memory-skill) 区分当前状态与可检索历史 | 接手时先看当前问题需要的依据，说明未核实的范围 |

检验方法：拿一个已有项目，换工具后只提供项目文件，不附原对话。若接手者仍能找回用户选择、未测项与下一步，优先沿用现有工作流，不增加强制模板。
