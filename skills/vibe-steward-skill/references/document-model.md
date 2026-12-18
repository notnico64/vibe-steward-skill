# Document Model

## Initialize or retrofit

Choose `minimal` for local work, `standard` for applications and research,
`server` for deployed services, or `client-server` for independently released
components sharing a protocol. Verify auto-detection against build files,
source and actual usage. For either server profile, read `server-projects.md`
before finalizing. Inventory the runtime if it might be newer than the repo.

Preview `python3 scripts/bootstrap_project.py ROOT --profile PROFILE --dry-run`.
For an authorized setup, omit `--dry-run` to add missing files. Existing files
are preserved. Use `--force` only if replacement was explicitly requested.
Compare existing rules with the current template and reconcile relevant gaps
without overwriting local conventions. Replace placeholders with evidence,
label unknowns, remove stale scope claims and avoid changing application code.
Do not manufacture history for a new project.

## Layered project memory

These are reading roles, not required directories. Reuse existing names and
indexes. A small project may need only sections in its existing files.

| Role | What belongs here | When to read |
|---|---|---|
| Entry | Current state and latest handoff: what is true, what is unsafe or unknown, what to do next | At entry with applicable project rules |
| Direction | Goals, constraints, decisions, plans and proposals, each retaining its own authority | Consult the relevant section when choosing scope or resolving a conflict |
| Live detail | A reusable analysis, procedure, acceptance plan or comparison with sources and limitations | Follow a focused link when doing that work or checking the basis of a claim |
| History | Superseded versions and earlier evidence with date, scope and replacement pointer | Trace a past choice or investigate a discrepancy, not to authorize new work |

Give each fact or decision one authoritative home. A topic explains it or
supplies evidence; it cannot approve a proposal, replace a binding constraint
or prove a test ran. Label planned checks separately from observed results.
Use a short summary and a relative link from the relevant parent, for example
`[Restore drill: verify the backup before changing formats](recovery/drill.md)`.
Only add a link when the target exists. A topic may serve several tasks; link
to it rather than creating a parallel record for each.

An optional index or database can locate project records by topic, status,
source section and revision. Retrieve a small matching passage and check its
current source before relying on it. A cache is not an independent decision
record. Keep durable work portable without the index; never require message
history, an extra model call or a database to resume a project.

## Proposal lifecycle

Keep stable proposal and decision IDs. Use `PROPOSED`, `NEEDS_RESEARCH`,
`NEEDS_USER_DECISION`, `ACCEPTED`, `DEFERRED`, `REJECTED`, `IMPLEMENTED`
or `SUPERSEDED`. Only user approval or explicit current task scope can justify
`ACCEPTED`. Record affected components, compatibility, runtime and approval
implications. Move approved work onto the roadmap as appropriate, record durable
choices with rationale, then mark verified delivery `IMPLEMENTED`. Update
current state only when facts change. Use the fields below as needed, omit empty
sections. Keep release evidence distinct from implementation.

## Contents

1. File roles
2. Proposal template
3. Decision template
4. Handoff template
5. Server/deployment fields
6. Historical-document marker

## 1. File roles

### AGENTS.md
Defines agent operating rules, document precedence, start/finish procedure, Git checkpoint policy, protected areas, deployment/change gates, and project-specific approval boundaries. Keep it stable and concise.

### docs/CURRENT_STATE.md
Current facts only: phase, working capabilities, active priorities, unresolved issues, environment/infrastructure facts, and deployed revision/state when relevant. Do not retain resolved investigations here.

### handoff/CURRENT_HANDOFF.md
Latest relay note only. Rewrite each time. Include the just-completed task, changes, tests, unresolved items, recommended next task, proposal IDs, Git state, and deployment state when relevant.

### docs/CHANGE_PROPOSALS.md
Potential future changes discovered during work. These are suggestions, not approved requirements.

### docs/ROADMAP.md
Approved future direction. A proposal should enter the roadmap only after user/current-task approval.

### docs/DECISIONS.md
Durable decisions and rationale. Use stable IDs such as `D-001`.

### docs/OPERATIONS.md
For deployed projects: runtime/service identity, observability, health checks, logs, backups, recovery, and operational boundaries. Do not store credentials or private keys.

### docs/DEPLOYMENT.md
For deployed projects: source-of-truth rules, target environments, deployment procedure, change gates, verification, and rollback. A documented procedure is not permission to execute deployment.

### docs/PROTOCOL.md
For multi-component systems: shared messages/API/contracts, compatibility expectations, and versioning behavior. Keep it aligned with real code/tests.

## 2. Proposal template

```markdown
## P-XXX — Short title

Status: PROPOSED
Created: YYYY-MM-DD
Updated: YYYY-MM-DD
Source: task/commit/agent if known
Category: PRODUCT | UI_UX | FEATURE | BUG | RELIABILITY | PERFORMANCE | SECURITY | ARCHITECTURE | PROTOCOL | DEPLOYMENT | OPERATIONS | INFRASTRUCTURE | TECH_DEBT | TESTING | OTHER
Affected components: [component names]
Compatibility impact: NONE | BACKWARD_COMPATIBLE | BREAKING | UNKNOWN
Runtime impact: NONE | APP_RESTART | SERVICE_CONFIG | HOST_CONFIG | NETWORK_INFRA | UNKNOWN
Deployment required: YES | NO | UNKNOWN

### Observation
What was actually observed?

### Why this matters
Why is this worth future attention?

### Suggested direction
A possible direction, not an approved implementation.

### Benefits
- ...

### Risks / trade-offs
- ...

### Dependencies
- ...

### Evidence
Files, tests, logs, runtime evidence, or docs that support the proposal.

### Recommended next step
Research, design options, ask user, prototype, or implement after approval.

### User decision required
YES | NO

### Follow-up history
- YYYY-MM-DD: ...
```

## 3. Decision template

```markdown
## D-XXX — Decision title

Status: ACTIVE | SUPERSEDED
Date: YYYY-MM-DD
Related proposal: P-XXX if applicable
Affected components: ...

### Context
What problem required a durable decision?

### Decision
What was chosen?

### Basis (when material)
Which constraint or comparison ruled out an alternative? Link to the reusable
detail and identify what would justify revisiting this choice.

### Consequences
What does this enable or constrain?

### Compatibility / deployment implications
Only when relevant.

### Security / operational implications
Only when relevant.
```

## 4. Handoff template

Use the short form for routine work. Preserve explicit user limits in plain
language even if the checker cannot detect their omission.

```markdown
# Current Handoff

- Completed: What actually changed.
- Scope: Confirmed choices, exclusions and open questions.
- Verification: What was checked, where, and what remains unverified.
- Risks: Relevant limits and recovery gaps.
- Next: First check and when to stop.
- Remote push performed: NO
- Deployment performed: NO
```

Replace the example values with observed facts. Follow the verification guide
for Git fields, deployments and significant tests. A `DIRTY` handoff is valid
with a reason and exact outstanding files. Never commit to satisfy a template.

## 5. Server/deployment fields

For a deployed project, `CURRENT_STATE.md` should include only verified facts such as:

```markdown
## Runtime / deployment state
- Source-of-truth repository: ...
- Production target: ...
- Runtime path: ...
- Service/process: ...
- Deployed revision: UNKNOWN | <git commit/tag/build id>
- Last verified health: ...
- Secrets/config locations: paths or mechanism only; never secret values

## Change boundaries
- Application layer: ...
- Deployment layer: ...
- Host/infrastructure layer: ...
- Secrets/runtime-state layer: ...
```

If the runtime contains code not yet represented in Git, state that explicitly. Do not claim a source-of-truth relationship until it has been reconciled.

## 6. Historical-document marker

Use at the top of stale but valuable investigation/specification material:

```markdown
> **STATUS: HISTORICAL REFERENCE**
> This document records an earlier project stage or investigation. It does not define the current project scope. Consult `AGENTS.md` and `docs/CURRENT_STATE.md` for current requirements.
```
