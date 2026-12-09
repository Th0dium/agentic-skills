# Foundations

Every line of [`SKILL.md`](skills/writing-instructions/SKILL.md) traces back to published work.
This file maps each part to its source, quotes the source briefly, and says what was
adapted. Lines marked **ours** come from our own testing (see [`evals/`](evals/)), not
from a source.

## Sources

| Key | Source | License |
|---|---|---|
| **A-BP** | Anthropic, [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | Anthropic docs |
| **A-SC** | Anthropic, [`skill-creator` SKILL.md](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | Apache-2.0 |
| **A-PG** | Anthropic, [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | Anthropic docs |
| **A-CE** | Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Anthropic blog |
| **OBRA** | Jesse Vincent (obra), [`writing-skills` SKILL.md](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md), superpowers | MIT |
| **OAI** | OpenAI, [`skill-creator` SKILL.md](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md) | Apache-2.0 |

No text is copied into `SKILL.md`; its wording is original. The ideas are credited below.

## Opening: "a capable agent who lacks your context"

- **A-PG:** "Think of Claude as a brilliant but new employee who lacks context on your norms and workflows."
- **A-BP:** "Default assumption: Claude is already very smart."
- *Adapted:* both halves together: assume skill, supply context.

## Writing

### Pick the altitude per part
- **A-BP:** "Match the level of specificity to the task's fragility and variability." Its image: a
  *narrow bridge with cliffs* needs exact steps, an *open field* needs only direction.
- **OAI:** the same "degrees of freedom" guidance, nearly word for word.
- **A-CE:** the "right altitude" is "the Goldilocks zone between two common failure modes":
  brittle hard-coded logic and vague guidance that "falsely assumes shared context".
- *Adapted:* "per part": one instruction text usually mixes both (e.g. soft triage, exact git commands).

### Explain why instead of insisting
- **A-SC:** "If you find yourself writing ALWAYS or NEVER in all caps, or using super rigid
  structures, that's a yellow flag — if possible, reframe and explain the reasoning so that
  the model understands why the thing you're asking for is important."
- **A-PG:** its text-to-speech example (explain *why* no ellipses), then: "Claude can generalize
  from the explanation."

### Keep it short
- **A-BP:** "The context window is a public good", and the test "Does this paragraph justify its token cost?"
- **A-SC:** "Remove things that aren't pulling their weight."

### Match the form to the failure
- **OBRA**, section *Match the Form to the Failure*: a table pairing each kind of baseline
  failure with the form of guidance that fixes it, backed by their head-to-head wording
  tests (prohibitions measurably backfired on wrong-shaped output).
- *Adapted:* the four rows condensed to one line each. OBRA's further advice (rationalization
  tables, red-flag lists) is left to their skill.

### A few clear examples beat a list of edge cases
- **A-CE:** teams "stuff a laundry list of edge cases into a prompt … We do not recommend
  this"; instead "curate a set of diverse, canonical examples".
- **A-PG:** examples should be relevant, diverse and structured.

## Editing

The editing half is where sources say least and our testing says most.

### Its form: a recipe
- **OBRA**'s own table: wrong-shaped output needs a "Positive recipe or contract: state what
  the output IS — its parts, in order". Our first version listed editing *preferences*; tested, it changed nothing,
  so it was rewritten as a recipe (**ours**, see [`evals/results.md`](evals/results.md)).

### 1. The cause, changed or removed
- **A-SC:** read the transcripts; if the skill makes the model waste time, "try getting rid of
  the parts of the skill that are making it do that and seeing what happens."
- **ours:** the incident behind this skill came from one line (a "safe slice … docs page"
  fallback); five new rules would not have fixed it, deleting the line did.

### 2. New lines only for uncovered behavior, worded for the class
- **A-SC:** "Rather than put in fiddly overfitty changes, or oppressively constrictive MUSTs …"
  and "Use theory of mind and try to make the skill general and not super-narrow to specific examples."
- **OBRA**, anti-pattern *Narrative Example*: "Too specific, not reusable".
- **OBRA:** "If the control doesn't exhibit the failure, there is nothing to fix — stop, don't author the guidance."
- **A-BP:** write "just enough content to address the gaps", not "anticipating requirements that might never materialize".
- **A-CE:** start minimal, then add instructions "based on failure modes found during initial testing".

### 3. One report line: line count before → after
- **ours:** makes growth visible. Instruction texts tend to grow one rule per incident.

### Before deleting, find what refers to it · Keep the author's voice
- **ours:** both from the same editing session (a deleted line was still referenced further
  down; edits drifted from the author's style).

### Testing pointer
- **A-SC** and **A-BP** ("Claude A" writes, "Claude B" uses): test with a fresh agent. `SKILL.md`
  defers to `skill-creator` for this rather than repeating it.

## Deliberately not taken
- **OBRA's "Iron Law"** (no edit without a failing test first, ever): right for discipline skills,
  too heavy for everyday instruction edits, and it conflicts with A-SC's warning about rigid MUSTs.
- **A-SC's "pushy" descriptions:** this skill's description is already broad; untested here.
- **A-PG's XML structuring and role prompts:** useful for prompts, but outside "how to write and edit".
- **Eval tooling:** A-SC already ships it.
