# Verifiable handoffs

Use Python 3.9+ and the project root, not the skill folder. Both scripts read
`handoff/CURRENT_HANDOFF.md`. They never execute claims, contact a provider,
or follow evidence links outside the project. Review original results before
acceptance. A file or commit proves existence, not a successful test.

- At transfer: `python3 scripts/check_handoff.py ROOT` includes evidence checks.
- For evidence alone: `python3 scripts/check_evidence.py ROOT`.
- Exit 0 means no structural errors, 1 means errors, 2 means bad arguments.
  `--strict` also fails on review warnings, incomplete or negative results.
  Legacy prose gets a review warning. Inspect it manually, do not replace a
  project's documentation just to satisfy the parser.

## Minimal relay

Use plain Markdown fields, one per line. For small changes one verification
line is enough. Omit the long form below in that case.

```markdown
- Completed: Adjusted a label.
- Scope: Wording only; the proposed layout change is still undecided.
- Verification: Checked the rendered label locally; other platforms not tested.
- Risks: None known.
- Next: None.
- Remote push performed: NO
- Deployment performed: NO
```

Manually compare the scope with the user's actual constraints. A passing
checker cannot tell whether a restriction was omitted or a proposal approved.

In Git projects add `Base revision`, `Final HEAD` and `Working tree` (`CLEAN`
or `DIRTY`). Use commit hashes, not branch names. Use `N/A` before the first
commit. For a handoff committed with the change, `Final HEAD: SELF` means the
commit containing this exact relay. Recheck after committing. For `DIRTY`, add
`If DIRTY, reason` and one `Uncommitted file` per path, relative to the root,
including the relay itself when modified. The plural field also accepts comma-
separated paths. Use singular fields if paths contain commas. Check staged,
unstaged and untracked files. Renames are compared as delete plus add.
For a deployment include `Deployed revision` and `Runtime verification`.
Verify the runtime separately. Never infer deployment from Git.

## Detailed verification

Use a structured block for significant changes. Repeat the heading for
independent runs. Record skipped checks and distinguish simulated inputs,
devices, real calls and production verification in the environment and limits.

```markdown
## Verification
- Status: PARTIAL
- Scope: Parser
- Environment: Local, simulated input
- Command: python3 -m unittest discover -s tests
- Result: 12 passed, 0 failed, 1 skipped
- Evidence: tests/test_parser.py
- Limitations: Integration test skipped; no external service used.
```

Use `PASSED`, `PARTIAL`, `FAILED` or `NOT_RUN`. For an executed run include
scope, environment, result and a command, method or evidence reference. For
`NOT_RUN` state why. Include `Limitations` for every incomplete or negative
result. A failed or skipped check cannot be labelled fully passed. Repeat
`Evidence` for each nonempty file (plain root-relative path), and optionally
add `Revision` for the tested commit hash. Record inaccessible private evidence
as a limitation rather than copying data into the project. Do not insert
secrets into commands. The checker does not parse arbitrary test logs.
