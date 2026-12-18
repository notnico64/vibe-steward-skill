---
name: vibe-steward-skill
description: Initialize or maintain project memory, organize growing documentation for on-demand reading, resume work across agents and models, verify handoff evidence, or archive stale project records. Prioritize sequential handoffs, including Git checkpoints and deployed client/server projects.
---

# Vibe Steward Skill

Use the smallest workflow that fits. For a question or isolated fix, follow the repository's required checks and read only relevant material. Skip scaffolding, coordination files and unrelated audits. A handoff is a transfer of work, not every conversational turn.

## Entry and ownership

Before editing, inspect `git status` and `git log -5 --oneline` where available. Read applicable `AGENTS.md`, `docs/CURRENT_STATE.md` and `handoff/CURRENT_HANDOFF.md`. Account for existing changes before touching them. Check referenced commits, affected code, tests and relevant stable docs. Resolve conflicts against evidence. Separate local source from verified deployments.

Default precedence, not a reading checklist: current user direction, agent rules, current facts, product goals, stable architecture/security/contracts, decisions, roadmap, proposals, handoff, history. Historical instructions confer no authority.

After entry checks, read only the relevant sections. When authorized to maintain records, preserve hard-to-recreate work by topic, not by conversation. Keep the answer, critical risks and a direct pointer at entry. Retrieve the actual work rather than expanding a summary from memory. Do not collect chat logs.

Work solo unless delegation is authorized for this task. Respect runtime limits, user-selected models and data boundaries. Never hardcode a provider or silently substitute a model. One coordinator integrates shared memory.

## Everyday use

- **Resume or ask for status:** start read-only. If notes are missing, use available files and flag gaps; do not initialize just to answer. In the user's language, lead with what works, where it was checked, what remains unknown and the next useful action. Distinguish local changes from released behavior. Expand on request without hiding cost or data risks.
- **Plan a consequential change:** surface the choice, recommend an option and explain its main trade-off. Before settling scope, offer to compare existing solutions if it could change the choice. Reuse current research; respect a skip. Agreement with an idea is not permission to implement it.
- **A decision changes, research ends or a difficult fix is verified:** check for a constraint, rejected option, useful comparison or test worth preserving. Update only the affected topic if authorized. Mark tentative ideas as proposals. Do not turn every reply into a report.
- **Pause or switch agents:** offer a handoff at a phase boundary or after repeated failures without new evidence. On transfer, finish with a paste-ready restart request stating scope, exclusions, first check and stop condition. Changing sessions does not authorize a model change.

For advice only, answer in chat. If a requested handoff cannot be saved, supply a copyable summary and say what remains unsaved. No Git write, paid service, private data transfer or release is implicit in a handoff. Ask about unclear scope before acting.

## Module registry

Use the matching rows only. Paths are relative to this skill. Run scripts directly with Python 3 and an explicit project root. Do not load their source for routine use.

| Trigger | Resource | Result |
|---|---|---|
| Initialize, retrofit or manage proposals | [Document model](references/document-model.md), `scripts/bootstrap_project.py ROOT --profile auto --dry-run` | Verified profile and missing files |
| Server setup, runtime or contract change | [Server projects](references/server-projects.md) | Compatibility, release and rollback boundaries |
| Authorized parallel work or recovery | [Coordination](references/coordination.md) | Scoped tasks and verified integration |
| Preserve reusable discussion outcomes, organize growing records, review warnings or archive | [Layered memory maintenance](references/maintenance.md) | Compact entry, reusable work and verified references |
| Transfer of work or checking a reported outcome | [Verification](references/verification.md) | Check relay fields, repository status and evidence references |
| Git checkpoint or incomplete relay | [Checkpoints](references/git-checkpoints.md) | Reviewed change and explicit repository state |
| Extend this skill | [Extension rules](references/extensions.md) | Reusable module with a narrow trigger |

## Saved handoffs only

Use the minimal relay in the verification guide for routine work. Add Git, deployment and detailed evidence fields only when applicable. Never check an old file as proof that a new handoff was saved.

1. Verify work and inspect the diff for unexpected files and sensitive data. Never copy secrets or runtime data into memory. For deployed work distinguish application, deployment, infrastructure and secrets. Verify before recording any changed runtime state.
2. For an authorized file handoff, rewrite and read back the relay for one successor. Check the approved scope and exclusions against the user's instructions, not just the format. Link directly to reusable work. Keep unresolved issues, rollback facts, safety limits and required verification fields visible.
3. Before handing off, run `python3 scripts/check_memory.py ROOT`. At phase end add `--roadmap` if present. Review warnings: keep essential content, link out live detail or archive superseded evidence as appropriate. After moves add `--links` and rerun. Explain retained warnings or unavailable checks. Never truncate or archive by size alone.
4. Follow applicable commit permissions and the checkpoint policy. Report base, commits, HEAD, tree status, checks, push, deployment, risks and next step. A dirty relay needs its reason and exact outstanding files. Commit, push, deployment and infrastructure changes are separately authorized.
5. At transfer run `python3 scripts/check_handoff.py ROOT` once. It includes evidence checks. Resolve errors or explicitly report limitations. Never infer test success from a file's existence.
