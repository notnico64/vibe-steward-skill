# Git Checkpoint Policy

## Purpose

Use Git to identify the baseline and distinguish saved work from changes visible only in the current checkout. A code checkpoint does not back up user data, ignored files or a running service.

## Default rule

When a task makes completed changes in a Git repository:

1. Run relevant tests/checks.
2. Review the diff and verify no secrets are being committed.
3. Stage and commit only the reviewed scope with explicit authorization for this task. Check existing staged work first. If ownership or permission is unclear, leave it untouched and explain what remains local.
4. Record base revision, created commit(s), final HEAD, working-tree state, push state, and deployment state in `handoff/CURRENT_HANDOFF.md`.

Do not initialize a repository or change Git state merely to prepare a handoff. Neither a template nor a prior session grants permission. If older project instructions assume automatic commits, flag the conflict before any Git write.

## Commit granularity

Prefer commits that are individually understandable, testable, and reversible. Suggest a checkpoint at stable milestones, especially before:

- a large refactor;
- a dependency/toolchain upgrade;
- a protocol/schema migration;
- a deployment;
- destructive file moves/deletions;
- switching to a materially different task.

## Uncommitted work

Report the actual working tree, even after a permitted commit. For `DIRTY`, record:

- why changes remain (including missing commit permission);
- the base revision;
- changed/untracked files;
- tests already run;
- whether the diff is complete/reviewable;
- what the next agent must preserve or resolve first.

Do not silently mix the current task with unexplained pre-existing dirty changes.

## Commit, push, deploy are separate

- **Commit**: authorized local code checkpoint, not a remote backup.
- **Push**: mutation of a remote repository. Require separate explicit authorization for the target and scope.
- **Deploy**: mutation of a runtime/production environment. Follow deployment/change gates independently of Git push.

A commit never implies authorization to push or deploy.

## Deployed projects

Prefer deploying a clean committed revision so production can be mapped to a Git hash/tag/build ID and rolled back reliably. Do not deploy a dirty working tree by default. If an emergency dirty-tree deployment is explicitly approved, record the exact diff or artifact hash and the verified runtime state.
