# Vibe Steward

[中文版 README](README.zh-CN.md)

**Keep your app going long after the first demo.**

Vibe Steward is a vibe coding workflow skill for people who want to build and maintain software with AI without becoming programmers. You decide what the product should do. Your coding agent keeps a record of what changed, what it checked, and what still needs your attention.

## “Can my family use this yet?”

You asked an agent to add photo uploads to a family album. A week later you open a different AI tool. Instead of digging through old chats, ask it to check the project and give you the short version. A useful answer might be:

> **Not yet.** Uploading one photo worked on the test computer. Nobody has tried it on a phone, and the family website still runs the old version.
>
> **Next:** Try uploading a photo from your phone on the test site. Check that it appears in the right album. We can decide whether to update the family site after that.

**Available today:** The skill guides agents through handoffs using plain Markdown files kept with your project. It asks the next agent to check the notes against the code and version history. You can switch tools or return months later without handing over a chat transcript.

**In design:** Choose how much detail you want, compare options by cost and risk, and see what needs your approval or a recovery plan. We're exploring an optional visual board for progress and decisions. There is no dashboard or built-in chat today.

## How it compares

| Workflow | The question it focuses on |
| --- | --- |
| [Planning with Files](https://github.com/OthmanAdi/planning-with-files) | Where did the task stop, and what did we learn? |
| [Superpowers](https://github.com/obra/superpowers) | How do we design, build, test, and review the change? |
| **Vibe Steward** | What can people actually use, what is still uncertain, and what do I need to decide? |

All three use written plans or records. Vibe Steward focuses on the person responsible for the product across many changes of agent. See the [product definition and comparison](docs/PRODUCT_GOALS.md) and [board research](docs/BOARD_RESEARCH.md) (both in Chinese).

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

If your coding tool supports skills, import just the [skill folder](skills/vibe-steward/). Look for **Vibe Steward** (`vibe-steward`). You can also read the [instructions](skills/vibe-steward/SKILL.md) directly.

With the skill available, try this at the end of a session:

> Use Vibe Steward to write a handoff for someone who hasn't seen this chat. Include what you tested, what remains uncertain, and the first thing to do next.

Then open a fresh chat in the same repository:

> Read the current state and latest handoff. Compare them with Git and the relevant code. Before editing, tell me what's changed since the handoff and where you'd resume.

## Check the notes

The Python checkers are in early development. They can flag broken links, missing evidence references, and inconsistent test counts. They can't tell you whether the software works.

To check this repository's own notes, run these read-only commands from the root with Python 3.9+:

```bash
python3 skills/vibe-steward/scripts/check_memory.py . --profile standard --roadmap --links --strict
python3 skills/vibe-steward/scripts/check_handoff.py . --strict
```
