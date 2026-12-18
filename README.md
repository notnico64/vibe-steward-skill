# Multi-Agent Lifecycle

[中文版 README](README.zh-CN.md)

**Pick up a coding project in a fresh chat without retelling its history.**

Multi-Agent Lifecycle is a skill for coding agents that keeps project context in plain Markdown alongside your code. You can switch models, come back weeks later, or hand the work to a teammate. The next reader needs the repository, not your chat history.

“Multi-agent” here usually means **one agent at a time**. The skill helps agents leave useful notes and check them against the code. It doesn't launch or schedule agents.

## What a handoff looks like

Imagine you open a project on Monday and find a note that says “CSV export fixed.” Would you ship it? Here's what a more useful note might say:

> **Changed:** CSV export now quotes fields that contain commas.
>
> **Verified:** All 12 local export tests passed, including the new `Paris, France` case.
>
> **Still open:** No test covers a line break inside a field. Nothing has been deployed.
>
> **Next:** Add a round-trip test with a two-line address before releasing.

Now you know where to start. The full handoff also records the Git revision and any uncommitted files, so you can check whether the note still matches your checkout.

## How it works

This repository uses the same layout. You can read these files without installing the skill:

| When you want to know… | Start here |
| --- | --- |
| What works today, and what are the limits? | [Current state](docs/CURRENT_STATE.md) |
| Where did the last session stop? | [Latest handoff](handoff/CURRENT_HANDOFF.md) |
| Why did we choose this approach? | [Decisions](docs/DECISIONS.md) |
| What's planned next? | [Roadmap](docs/ROADMAP.md) |

At each transfer, the agent rewrites the handoff for the next reader. Older investigations move to [history](docs/history/) so you can look up the details without reading them every session. A one-off fix doesn't need the full layout.

## Try it

The [skill folder](skills/multi-agent-lifecycle/) contains everything the agent needs. If your client supports skills, import that folder rather than the whole repository. You can also read the [instructions](skills/multi-agent-lifecycle/SKILL.md) directly.

With the skill available, try this at the end of a session:

> Use Multi-Agent Lifecycle to write a handoff for someone who hasn't seen this chat. Include what you tested, what remains uncertain, and the first thing to do next.

Then open a fresh chat in the same repository:

> Read the current state and latest handoff. Compare them with Git and the relevant code. Before editing, tell me what's changed since the handoff and where you'd resume.

## Check the notes

The Python checkers are in early development. They can flag broken links, missing evidence references, and inconsistent test counts. They can't tell you whether the software works.

To check this repository's own notes, run these read-only commands from the root with Python 3.9+:

```bash
python3 skills/multi-agent-lifecycle/scripts/check_memory.py . --profile standard --roadmap --links --strict
python3 skills/multi-agent-lifecycle/scripts/check_handoff.py . --strict
```
