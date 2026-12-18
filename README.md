# Vibe Steward Skill

[中文版 README](README.zh-CN.md)

**Keep your app going long after the first demo.**

Vibe Steward Skill helps you build and maintain software with AI without becoming a programmer. You decide what the product should do. Your coding agent keeps a record of what changed, what it checked, and what still needs your attention.

## “Can my family use this yet?”

You asked an agent to add photo uploads to a family album. A week later you open a different AI tool. Instead of digging through old chats, ask it to check the project and give you the short version. A useful answer might be:

> **Not yet.** Uploading one photo worked on the test computer. Nobody has tried it on a phone, and the family website still runs the old version.
>
> **Next:** Try uploading a photo from your phone on the test site. Check that it appears in the right album. We can decide whether to update the family site after that.

**Available today:** The skill guides agents through handoffs using plain Markdown files kept with your project. It asks the next agent to check the notes against the code and version history. You can switch tools or return months later without handing over a chat transcript.

## Scope

This repository maintains the standalone skill. **Vibe Steward** is the name reserved for a future agent. You don't need that agent, Pi, or a separate database to use the skill.

## How it compares

| Workflow | The question it focuses on |
| --- | --- |
| [Planning with Files](https://github.com/OthmanAdi/planning-with-files) | Where did the task stop, and what did we learn? |
| [Superpowers](https://github.com/obra/superpowers) | How do we design, build, test, and review the change? |
| **Vibe Steward Skill** | What can people actually use, what is still uncertain, and what do I need to decide? |

All three use written plans or records. Vibe Steward Skill focuses on what the person responsible for the product needs to know after the work changes hands. See the [product goals](docs/PRODUCT_GOALS.md) and [comparison of related workflows](docs/COMPETITIVE_RESEARCH.md) in Chinese.

## How it works

This repository uses the same layout. You can read these files without installing the skill:

| When you want to know… | Start here |
| --- | --- |
| What works today, and what are the limits? | [Current state](docs/CURRENT_STATE.md) |
| Where did the last session stop? | [Latest handoff](handoff/CURRENT_HANDOFF.md) |
| Why did we choose this approach? | [Decisions](docs/DECISIONS.md) |
| What's planned next? | [Roadmap](docs/ROADMAP.md) |

At each transfer, the agent rewrites the handoff for the next reader. Keep the current answer, risks, and next step visible. Link to [detailed work plans](docs/ROADMAP.md) or [research](docs/COMPETITIVE_RESEARCH.md) when the reader needs them. Only superseded material belongs in [history](docs/history/). Small projects can use sections instead of extra files.

## Try it

If your coding tool supports skills, import just the [skill folder](skills/vibe-steward-skill/). Look for **Vibe Steward Skill** (`vibe-steward-skill`). You can also read the [instructions](skills/vibe-steward-skill/SKILL.md) directly.

With the skill available, try this at the end of a session:

> Use $vibe-steward-skill to update the handoff. Include what I approved, what I ruled out, and what you did and didn't test. Give me a one-line prompt for the next chat. Don't commit or push.

Then open a fresh chat in the same repository:

> Read the current state and latest handoff. Compare them with Git and the relevant code. Before editing, tell me what's changed since the handoff and where you'd resume.

For advice only, say “Read only, answer here.” If the agent can't save a handoff, you can copy it from chat. Check older projects for automatic commit rules: the updated template leaves existing instructions untouched.

## Check the notes

The Python checkers are in early development. They can flag broken links, missing evidence references, and inconsistent test counts. They can't tell you whether the software works.

The [size checks](skills/vibe-steward-skill/references/maintenance.md) prompt a review of entry documents, not a limit on topic pages. The strict commands below also fail on review warnings. They never shorten files.

To check this repository's own notes, run these read-only commands from the root with Python 3.9+:

```bash
python3 skills/vibe-steward-skill/scripts/check_memory.py . --profile standard --roadmap --links --strict
python3 skills/vibe-steward-skill/scripts/check_handoff.py . --strict
```
