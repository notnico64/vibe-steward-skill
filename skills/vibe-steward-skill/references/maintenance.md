# Keeping project knowledge usable as it grows

The coordinator owns cleanup. Replace the previous handoff at each real relay.
Review affected sections when a phase closes, a release replaces a baseline,
an investigation ends, a decision supersedes a rule, or a size/history warning
appears. Do not reorganize an unrelated repository during a small task.

## Read by question

After the required entry checks, identify the question, scope and evidence
needed. Use an existing summary, headings or targeted search to locate the
relevant section. Check the applicable constraints and original evidence for
consequential claims. Stop when you can answer, explain the limits and name
the next safe step. A link is a route, not a request to load every descendant.

If a link is broken, the version has changed or two sources disagree, look for
the current owner and verify the affected claim. State what is unknown if the
conflict remains. Do not assume a recent note supersedes an approved decision.
Use history for provenance, not as a substitute for missing current authority.

## Preserve the work, not the conversation

When a design choice, investigation or difficult fix settles, ask: **Would
keeping only the conclusion force the next reader to repeat costly work,
retry a disproven approach or misunderstand the user's scope?** If not,
skip extra notes. Do not create one record per turn or session. For advice
only, offer a reusable excerpt if helpful; do not write without permission.

If so, keep the smallest self-contained result that avoids that loss:

- Reuse the actual comparison, worked example, agreed wording or reproduction
  steps when they matter. Link directly to existing durable evidence. If the
  only copy is in the current discussion, preserve the shareable work product
  itself in the relevant topic, not just a summary or a private chat link.
- Distinguish what the user chose from recommendations, assumptions and
  observations. Keep the decisive trade-off, rejected alternative or exception
  and the condition that would change the answer. An unapproved design may
  still be useful; keep it labeled as a proposal.
- Update only what changed. Preserve valid detail and note what superseded
  an earlier conclusion. Do not regenerate unchanged sections or add another
  summary at every handoff. If a source is missing, identify the gap instead
  of inventing details, quotations or approval.

Check the result without the chat: can a successor find the relevant part,
explain why it applies and perform the next check without repeating the
investigation? If not, restore the missing fact or example, not the transcript.
Keep sensitive or unrelated material out. A document update never authorizes
searching private sessions, recording messages or calling a summarization service.

## Keep, split or archive

Only reorganize within the authorized documentation scope. For read-only
work, suggest the change without creating files. Choose by usefulness, not age
or size. A completed investigation can still guide current work.

| Situation | Action |
|---|---|
| The next reader needs it to avoid a mistake | Keep the constraint, open risk, approval boundary, verification limit or recovery pointer in the entry even if review still flags it. Keep all required relay fields inline. |
| Detail is still useful but has a distinct audience, changes independently or obscures the next action | Use an existing section or focused topic. Keep a short conclusion and a direct link where that question arises. |
| A topic is itself hard to navigate | Add headings or a compact question-to-section index first. Split only independently useful subjects. Avoid empty folders, mirrored summaries and chains of index pages. |
| A version or conclusion has been replaced | Preserve the old basis as history, mark the replacement and retain any still-active exception in current records. |

For a live topic, record the question, scope, conclusion, source or tested
revision, unresolved points and what would warrant rechecking. Include only
useful fields. Label recommendations and pending approvals. Update the topic
and its parent summary together when the answer changes. A detailed topic
has no default size budget; keep it navigable rather than padding or clipping it.

Examples:

- For a deployed service, keep “new release not verified; use the previous
  rollback point” visible. Link to the current recovery procedure and its
  last drill. Archive a replaced procedure, not the still-applicable drill.
- For a local data conversion, keep “no verified backup; do not overwrite”
  visible. Link to the current format comparison and sample checks. Correcting
  a label does not require reading that comparison or reorganizing the project.

## Move safely

1. Inspect headings and flagged ranges first. Preserve active obligations,
   unresolved failures, uncertainty, approvals still needed, compatibility
   constraints, recovery pointers and the last verified deployment. Reconcile
   contradictions with evidence before moving anything.
2. Reuse existing reports, decisions and commits. For new topics, follow the
   project's layout. For superseded material use dated, non-overwriting files
   in `docs/history/` or the project's archive. Mark history with date, scope,
   source revision if known and a link to the current record. Preserve IDs.
   Never copy credentials, private payloads or mutable data into project memory.
3. Verify the destination and its evidence before removing any duplicate.
   Repair incoming links, outgoing relative paths and anchors. Check that a
   reader starting at the relevant entry can find the topic and distinguish
   current guidance from history. A link check alone cannot detect an orphan.
4. Review the diff for lost facts. If interrupted, a write fails or ownership
   is unclear, keep the source, report any partial changes and identify what
   still needs checking. Never claim that a move completed without verification.

## Read-only checks

Run `python3 scripts/check_memory.py ROOT` with Python 3.9+ at handoff. It reads only the two
active entry points by default. Review thresholds are 6,000 Unicode characters
or 100 lines for state, 3,000 or 60 for handoff. These are adjustable heuristics,
not token counts or truncation rules. `--roadmap` adds a phase-end review of
`docs/ROADMAP.md` (8,000 characters or 120 lines). Exceeding either value
triggers review. Other documents, including live topics, have no size check.
`--profile NAME` checks expected files, not a maximum file count.

Use `--help` for per-run overrides, e.g. `--state-lines 150` changes only the
state line threshold. Follow project policy; do not raise thresholds just to
clear a warning. If essential content warrants a larger budget, explain why
and propose a documented project-specific setting. The checker never rewrites
files. An accepted warning still fails a run that uses `--strict`.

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
