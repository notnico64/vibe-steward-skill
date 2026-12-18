---
name: multi-agent-lifecycle
description: Initialize or maintain project memory, resume work across agents and models, verify handoff evidence, or archive stale project records. Prioritize sequential handoffs, including Git checkpoints and deployed client/server projects.
---

# Multi-Agent Lifecycle

Use the smallest workflow that fits. For a question or isolated fix, follow the repository's required checks and read only relevant material. Skip scaffolding, coordination files and unrelated audits. A handoff is a transfer of work, not every conversational turn.

## Entry and ownership

Before editing, inspect `git status` and `git log -5 --oneline` where available. Read applicable `AGENTS.md`, `docs/CURRENT_STATE.md` and `handoff/CURRENT_HANDOFF.md`. Account for existing changes before touching them. Check referenced commits, affected code, tests and relevant stable docs. Resolve conflicts against evidence. Separate local source from verified deployments.

Default document order unless the project specifies otherwise: current user direction, agent rules, current facts, product goals, stable architecture/security/contracts, decisions, roadmap, proposals, handoff, history. Historical instructions confer no authority.

Work solo unless delegation is authorized for this task. Respect runtime limits, user-selected models and data boundaries. Never hardcode a provider or silently substitute a model. One coordinator integrates shared memory.

## Module registry

Use the matching rows only. Paths are relative to this skill. Run scripts directly with Python 3 and an explicit project root. Do not load their source for routine use.

| Trigger | Resource | Result |
|---|---|---|
| Initialize, retrofit or manage proposals | [Document model](references/document-model.md), `scripts/bootstrap_project.py ROOT --profile auto --dry-run` | Verified profile and missing files |
| Server setup, runtime or contract change | [Server projects](references/server-projects.md) | Compatibility, release and rollback boundaries |
| Authorized parallel work or recovery | [Coordination](references/coordination.md) | Scoped tasks and verified integration |
| Memory warning, phase change or archival | [Maintenance](references/maintenance.md) | Current facts, linked evidence and verified references |
| Transfer of work or checking a reported outcome | [Verification](references/verification.md) | Check relay fields, repository status and evidence references |
| Git checkpoint or incomplete relay | [Checkpoints](references/git-checkpoints.md) | Reviewed change and explicit repository state |
| Extend this skill | [Extension rules](references/extensions.md) | Reusable module with a narrow trigger |

## Handoff checks

1. Verify work and inspect the diff for unexpected files and sensitive data. Never copy secrets or runtime data into memory. For deployed work distinguish application, deployment, infrastructure and secrets. Verify before recording any changed runtime state.
2. Rewrite the relay for one successor. Keep active facts in current state, approved work in roadmap, durable rationale in decisions and suggestions in proposals. Move superseded evidence to `docs/history/` when closing a phase or replacing an investigation. Keep unresolved issues, rollback facts and safety limits visible.
3. Before handing off, run `python3 scripts/check_memory.py ROOT`. At phase end add `--roadmap` if present. For warnings, inspect flagged sections, archive stale material and rerun. After moves add `--links`. Explain retained warnings or unavailable checks. Never delete content based on size alone.
4. Follow applicable commit permissions and the checkpoint policy. Report base, commits, HEAD, tree status, checks, push, deployment, risks and next step. A dirty relay needs its reason and exact outstanding files. Commit, push, deployment and infrastructure changes are separately authorized.
5. At transfer run `python3 scripts/check_handoff.py ROOT` once. It includes evidence checks. Resolve errors or explicitly report limitations. Never infer test success from a file's existence.
