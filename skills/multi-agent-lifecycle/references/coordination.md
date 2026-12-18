# Coordinating authorized work

Keep project type, task risk and worker count independent. Use current user
authorization and actual runtime capabilities. No module grants delegation,
private data transfer, paid calls or recursive delegation. Never load a model
list for a solo task.

- Establish one integration owner. Agree on shared interfaces, compatibility,
  failure cases and acceptance examples before parallel edits. Separate writers
  by file or worktree. Serialize overlapping edits.
- Send each worker only the objective, baseline, allowed files, dependencies,
  restrictions and checks needed. The coordinator owns shared documents,
  integration and final handoff. Other workers return findings and evidence.
- Use existing task tracking for short work. Persist IDs, status, owner, scope,
  evidence and remaining dependencies only when recovery or transfer needs it.
- Before accepting work, inspect actual diffs, command results, artifacts and
  integration checks. A plan, empty response or completion message alone proves
  nothing. Distinguish simulated, live and unverified outcomes.
- On interruption inspect running jobs, saved checkpoints and external effects
  first. Retry only bounded, safe work. Reconcile requests with side effects
  before retrying. Report unavailable capabilities rather than switching models
  without permission. Preserve completed work when recovering a failed task.
