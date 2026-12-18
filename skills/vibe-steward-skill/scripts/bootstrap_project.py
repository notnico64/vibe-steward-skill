#!/usr/bin/env python3
"""Create a project-memory scaffold for agent handoffs.

Safe by default:
- existing files are preserved unless --force is supplied;
- --dry-run shows what would be created;
- --profile auto uses conservative repository heuristics and must be verified.

The generated files are templates and must be filled with verified project facts.
"""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, Iterable, Tuple

PROFILES = ("auto", "minimal", "standard", "server", "client-server")

BASE_FILES: Dict[str, str] = {
    "AGENTS.md": """# Agent Working Agreement

## Project status
Read `docs/CURRENT_STATE.md` before making changes. Do not rely on prior chat history.

## Documentation priority (not a reading checklist)
1. Current explicit user instruction
2. `AGENTS.md`
3. `docs/CURRENT_STATE.md`
4. Stable product/architecture/security/protocol docs
5. `docs/DECISIONS.md`
6. `docs/ROADMAP.md`
7. `docs/CHANGE_PROPOSALS.md`
8. `handoff/CURRENT_HANDOFF.md`
9. `docs/history/**`

## Start every work session
- Inspect `git status` and recent commits when Git is available.
- If the tree is already dirty, determine whether `handoff/CURRENT_HANDOFF.md` explains those changes before editing; do not silently absorb or overwrite unexplained work.
- Read `docs/CURRENT_STATE.md` and `handoff/CURRENT_HANDOFF.md`.
- Follow only task-relevant sections and links. Retrieve the underlying work instead of guessing details from a summary. Do not load all topics or history by default.
- Treat proposals as suggestions, not approved requirements.
- Surface material conflicts between docs, code, and runtime evidence.

## Finish work and transfer when requested
- Run relevant tests/build/checks.
- Review the diff, including a secret-leak check where relevant.
- For advice or read-only work, answer in chat without changing files. Explain what works, what is unverified and what to do next in the user's language.
- Before updating records, confirm the task permits it. At a changed decision, completed investigation or verified fix, check for reusable results and scope limits.
- Update current state only if project facts changed.
- Record durable decisions only when a decision was actually made.
- Add meaningful future suggestions to `docs/CHANGE_PROPOSALS.md`.
- At transfer, one owner updates and reads back `handoff/CURRENT_HANDOFF.md` if permitted. Preserve confirmed scope, exclusions, verification limits and the first check for a new session. If unsaved, say so and provide a copyable restart request instead.
- Check a saved relay with the available workflow's `scripts/check_handoff.py` or verify evidence and Git state manually. A format check cannot establish completeness.
- Keep current risks, constraints, verification limits and recovery pointers visible. Link to reusable detail from the relevant summary. Use existing sections before adding topic files.
- When authorized, preserve hard-to-repeat results by topic, not chat logs. Keep the useful comparison, example or test steps and why the choice might change. Update only changed details; skip routine discussion notes.
- At phase changes or handoff, move superseded evidence to `docs/history/` and repair links. Use `scripts/check_memory.py` when available or review manually. Size prompts review, never automatic truncation or archival.
- Keep project-specific rules here. Shared workflow modules stay generic and model-independent.
- A local commit does not authorize `git push` or deployment; those are separate actions.

## Git checkpoint policy
- Inspect Git read-only by default. Repository initialization, local commits, pushes and deployment each require explicit authorization for the current task. Neither a handoff nor this template grants it.
- Suggest a code checkpoint before risky changes. It cannot restore user data. For an authorized commit review the staged files and include only the approved changes.
- Dirty handoff: record base revision, reason, exact changed files, tests, and what the next agent must preserve.
- Never commit secrets or mutable runtime state just to make the tree clean.

## Project-specific protected areas
TODO: List files, services, deployment targets, host infrastructure, or data that require explicit approval before modification.

## Production / infrastructure rule
Application work does not automatically authorize deployment, service configuration changes, host/network changes, or secret handling. Define project-specific change gates here when a deployed runtime exists.
""",
    "docs/CURRENT_STATE.md": """# Current State

Updated: TODO

## Project phase
TODO

## Working capabilities
- TODO

## Current priorities
1. TODO

## Environment / infrastructure status
- TODO

## Known unresolved issues
- TODO
""",
    "docs/CHANGE_PROPOSALS.md": """# Change Proposals

Potential future changes discovered during work. A proposal is not an approved requirement.

Statuses: `PROPOSED`, `NEEDS_RESEARCH`, `NEEDS_USER_DECISION`, `ACCEPTED`, `DEFERRED`, `REJECTED`, `IMPLEMENTED`, `SUPERSEDED`.

For deployed or multi-component projects, include affected components, compatibility impact, runtime/deployment impact, and approval requirements.

No proposals recorded yet.
""",
    "handoff/CURRENT_HANDOFF.md": """# Current Handoff

- Completed: Created the initial handoff template only.
- Scope: No implementation or release is authorized by this template.
- Risks: Project facts and user constraints still need verification.
- Next: Check the current files and confirm what is in and out of scope before editing.
- Remote push performed: NO
- Deployment performed: NO

## Verification
- Status: NOT_RUN
- Limitations: Scaffold only. Replace this record with actual results before transfer.

## Before transfer
For Git projects add `Base revision`, `Final HEAD` and `Working tree`. For `DIRTY`, add `If DIRTY, reason` and an `Uncommitted file` line per path. Do not commit just to prepare a handoff.
""",
    "docs/history/README.md": """# Historical Reference

Keep superseded material here as dated evidence. Point to its replacement. Keep still-applicable research with the relevant live topic.

Historical material does not define current project scope unless explicitly re-adopted.
""",
}

STANDARD_FILES: Dict[str, str] = {
    "docs/PRODUCT_GOALS.md": """# Product / Project Goals

## Long-term goal
TODO

## Current phase goal
TODO

## Non-goals for the current phase
- TODO

## Stable constraints
- TODO
""",
    "docs/ARCHITECTURE.md": """# Architecture

## Overview
TODO

## Components
- TODO

## Data / control flows
TODO

## Protected boundaries
- TODO
""",
    "docs/DECISIONS.md": """# Decisions

Record durable decisions with stable IDs such as `D-001`. Include the decisive constraint, relevant alternatives, evidence and reasons to revisit when material.

No decisions recorded yet.
""",
    "docs/ROADMAP.md": """# Roadmap

Keep approved direction and completion criteria here. Link to detailed plans or evidence when needed. Suggestions remain proposals.

## Near term
- TODO

## Later
- TODO
""",
}

SERVER_FILES: Dict[str, str] = {
    "docs/SECURITY.md": """# Security

## Trust boundaries
- TODO

## Authentication / authorization
- TODO

## Secret handling
- Record secret locations/mechanisms only; never secret values.

## Transport / data protection
- TODO

## Protected infrastructure
- TODO
""",
    "docs/OPERATIONS.md": """# Operations

## Runtime / service identity
- Environment/target: TODO
- Service/process: TODO
- Runtime path: TODO

## Observability
- Logs: TODO
- Health check: TODO
- Metrics/diagnostics: TODO

## Backup / recovery
- Backup mechanism: TODO
- Recovery/rollback reference: TODO

## Operational boundaries
- TODO

Do not store credentials, private keys, session values, or secret contents in this document.
""",
    "docs/DEPLOYMENT.md": """# Deployment

## Source of truth
TODO: State whether the repository is authoritative. If production may contain newer code, reconcile it before claiming this.

## Targets / environments
- TODO

## Deployment procedure
1. Start from a reviewed, committed application revision.
2. Confirm the working tree is clean unless an explicit emergency exception has been approved.
3. TODO

## Change gates
- Application code: TODO
- Deployment/service config: TODO
- Host/infrastructure: TODO
- Secrets/runtime state: never copy into the repository as ordinary project files.

## Verification
- Record the exact deployed commit/tag/build ID after successful runtime verification.
- TODO

## Rollback
- TODO

## Dirty-tree emergency exception
Do not deploy uncommitted source by default. If the user explicitly authorizes an emergency dirty-tree deployment, record the reason plus the exact diff or built-artifact hash so the deployed state remains reconstructable.

Documenting a deployment procedure does not itself authorize production changes. A local commit also does not authorize push or deployment.
""",
}

CLIENT_SERVER_FILES: Dict[str, str] = {
    "docs/PROTOCOL.md": """# Protocol / Shared Contract

## Components
- Client(s): TODO
- Server/service(s): TODO

## Contract overview
TODO

## Compatibility expectations
- Unknown messages/fields: TODO
- Minimum compatible versions: TODO / not yet defined
- Deployment order constraints: TODO

## Versioning / capability negotiation
TODO; do not add versioning complexity unless the project needs it.

## Contract tests
- TODO
""",
}

SERVER_CURRENT_STATE_SUFFIX = """

## Runtime / deployment state
- Source-of-truth repository: TODO / UNKNOWN
- Production target: TODO / UNKNOWN
- Runtime path: TODO / UNKNOWN
- Service/process: TODO / UNKNOWN
- Deployed revision: UNKNOWN
- Last verified health: TODO / UNKNOWN
- Secrets/config locations: TODO paths/mechanisms only; never values

## Change boundaries
- Application layer: TODO
- Deployment layer: TODO
- Host/infrastructure layer: TODO
- Secrets/runtime-state layer: TODO
"""

CLIENT_SERVER_ARCH_SUFFIX = """

## Shared protocol boundary
TODO: Identify contracts shared by independently deployed components and how compatibility is preserved.

## Deployment independence
TODO: State whether components can be upgraded independently and any current compatibility constraints.
"""


def exists_any(root: Path, patterns: Iterable[str]) -> bool:
    for pattern in patterns:
        if any(root.glob(pattern)):
            return True
    return False


def detect_profile(root: Path) -> Tuple[str, list[str]]:
    """Return a conservative profile suggestion and the signals behind it."""
    signals: list[str] = []

    client = exists_any(
        root,
        (
            "**/AndroidManifest.xml",
            "**/settings.gradle",
            "**/settings.gradle.kts",
            "**/package.json",
            "**/vite.config.*",
            "**/next.config.*",
        ),
    )
    if client:
        signals.append("client/application build files detected")

    server = exists_any(
        root,
        (
            "**/Dockerfile",
            "**/docker-compose.yml",
            "**/docker-compose.yaml",
            "**/compose.yml",
            "**/compose.yaml",
            "**/*.service",
            "**/requirements.txt",
            "**/pyproject.toml",
            "**/go.mod",
            "**/Cargo.toml",
            "**/server/**",
            "**/backend/**",
            "**/deploy/**",
            "**/k8s/**",
            "**/helm/**",
        ),
    )
    if server:
        signals.append("server/deployment indicators detected")

    # Avoid claiming client-server merely because a generic package.json and pyproject coexist.
    named_split = any((root / name).exists() for name in ("server", "backend")) and any(
        (root / name).exists() for name in ("android", "client", "frontend", "app")
    )
    if named_split:
        signals.append("separate client and server directories detected")
        return "client-server", signals
    if server:
        return "server", signals
    if client:
        return "standard", signals
    return "standard", ["no strong server/client split detected"]


def files_for_profile(profile: str) -> Dict[str, str]:
    files = dict(BASE_FILES)
    if profile == "minimal":
        return files

    files.update(STANDARD_FILES)

    if profile in ("server", "client-server"):
        files.update(SERVER_FILES)
        files["docs/CURRENT_STATE.md"] = files["docs/CURRENT_STATE.md"].rstrip() + SERVER_CURRENT_STATE_SUFFIX + "\n"

    if profile == "client-server":
        files.update(CLIENT_SERVER_FILES)
        files["docs/ARCHITECTURE.md"] = files["docs/ARCHITECTURE.md"].rstrip() + CLIENT_SERVER_ARCH_SUFFIX + "\n"

    return files


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_root", help="Project directory to initialize")
    parser.add_argument(
        "--profile",
        choices=PROFILES,
        default="auto",
        help="Scaffold profile; auto makes a conservative suggestion from repository signals",
    )
    parser.add_argument("--dry-run", action="store_true", help="Show planned changes without writing files")
    parser.add_argument("--force", action="store_true", help="Overwrite existing scaffold files")
    args = parser.parse_args()

    root = Path(args.project_root).expanduser().resolve()
    if not args.dry_run:
        root.mkdir(parents=True, exist_ok=True)

    detected, signals = detect_profile(root)
    profile = detected if args.profile == "auto" else args.profile
    files = files_for_profile(profile)

    print(f"Project root: {root}")
    if args.profile == "auto":
        print(f"Auto profile suggestion: {profile}")
        print("Signals:")
        for signal in signals:
            print(f"  - {signal}")
        print("Verify this profile against the real project before treating the scaffold as authoritative.")
    else:
        print(f"Selected profile: {profile}")

    created, preserved, would_create = [], [], []
    for rel, content in files.items():
        path = root / rel
        if path.exists() and not args.force:
            preserved.append(rel)
            continue
        if args.dry_run:
            would_create.append(rel)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        created.append(rel)

    if args.dry_run:
        print("Would create/overwrite:")
        for item in would_create:
            print(f"  + {item}")
    else:
        print("Created/overwritten:")
        for item in created:
            print(f"  + {item}")

    if preserved:
        print("Preserved existing files:")
        for item in preserved:
            print(f"  = {item}")

    print("\nNext: inspect the project and replace TODO/UNKNOWN placeholders with verified facts.")
    if profile in ("server", "client-server"):
        print("Also verify application/deployment/infrastructure/secrets boundaries and deployed revision before server work.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
