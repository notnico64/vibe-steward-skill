# Keeping active documents short

The coordinator owns cleanup. Replace the previous handoff at each real relay.
Review affected sections when a phase closes, a release replaces a baseline,
an investigation ends, a decision supersedes a rule, or a size/history warning
appears. Do not reorganize an unrelated repository during a small task.

## Review and archive

1. Inspect headings and flagged ranges first. Preserve active obligations,
   unresolved failures, uncertainty, approvals still needed, compatibility
   constraints, recovery pointers and the last verified deployment. Reconcile
   contradictions with evidence before moving anything.
2. Move completed investigations, old experiments, repeated release details
   and superseded plans into dated, non-overwriting files in `docs/history/`
   or the project's documented archive. Prefer linking existing test reports,
   decisions or commits over making another snapshot. Preserve stable IDs.
   Never archive credentials, private payloads or mutable data.
3. Mark moved material historical with date, scope, source revision if known,
   and a link to current state. Leave one concise outcome and a relative link
   at the active entry where needed. Update incoming references, outgoing
   relative paths and anchors. Keep an index when it helps discovery.
4. Review the diff for lost facts. Verify archived evidence and links before
   dropping redundant active copies. Where ownership or relevance is unclear,
   retain the section and report why. Record unresolved cleanup in the relay.

## Read-only checks

Run `python3 scripts/check_memory.py ROOT` with Python 3.9+ at handoff. It reads only the two
active entry points by default. Review thresholds are 6,000 Unicode characters
or 100 lines for state, 3,000 or 60 for handoff. These are adjustable heuristics,
not token counts or truncation rules. Use `--help` for overrides. `--roadmap`
adds a phase-end review. `--profile NAME` checks expected files.

After moving documents, use `--links` to check local inline Markdown links in
root Markdown, `docs/` and `handoff/`. It skips hidden files, symlinks, fenced
code and external URLs. Heading anchors are approximate. Inspect unusual Markdown,
reference-style links and ambiguous anchors manually. Diagnostics are capped.
Exit 0 permits advisory warnings, 1 indicates an error or strict-mode warning,
and 2 indicates invalid arguments. `--strict` lets an existing authorized CI
job enforce review. This skill installs no background jobs or Git hooks.

If Python is unavailable, inspect lengths, stale headings, active obligations,
links and archive changes manually. A clean report cannot establish that prose
is factually current.
