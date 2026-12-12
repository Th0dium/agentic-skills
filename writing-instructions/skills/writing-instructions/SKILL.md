---
name: writing-instructions
description: Use when writing or editing any instructions an agent will follow — prompts, system prompts, CLAUDE.md, skills, task briefs, subagent prompts, rules files — including small edits made to fix an agent's misbehavior.
---

# Writing instructions

Instructions are read by a capable agent who lacks your context. Give it what it can't
know (goal, constraints, the why) and trust it with the rest.

## Writing
- **Pick the altitude per part.** Judgment work (many paths are fine) gets the goal,
  the reasons and a few heuristics. Fragile work (one safe path: exact commands, file
  formats) gets exact steps. One text often needs both.
- **Explain why instead of insisting.** A reason lets the agent handle cases you never
  listed; all-caps ALWAYS/NEVER is a sign a reason is missing.
- **Keep it short.** Leave out what a smart agent already knows. Every line should earn
  its place.
- **Match the form to the failure:**
  - knows the rule, skips it under pressure → a firm rule plus the excuses to watch for
  - right content, wrong shape → describe what the output is, not a list of don'ts
  - keeps forgetting a part → make it a slot in the template it fills in
  - should act only sometimes → "if <something observable>, …", not a rule with exceptions
- **A few clear examples beat a list of edge cases.**

## Editing (usually after an agent misbehaved)
An edit consists of, in this order:
1. **The cause, changed or removed.** Quote the existing line(s) that led the agent to
   the bad behavior, and rewrite or delete them. One bad line can produce many bad
   behaviors, so look here before writing anything new.
2. **New lines only for behavior the text doesn't already cover,** worded for the whole
   class of failure, not the incident (no tools, files or names from that one run).
3. **One report line:** line count before → after, and why if it grew.

Before deleting, find what else in the text refers to it. Keep the author's structure and
voice.

For skills that matter, test with a fresh agent (see the `skill-creator` skill).
