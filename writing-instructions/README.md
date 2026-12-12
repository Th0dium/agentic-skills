# writing-instructions

An agent skill for **writing and editing instructions that other agents follow**: prompts,
system prompts, `CLAUDE.md`, skills, task briefs, subagent prompts.

It isn't written from scratch. Each line condenses published guidance from Anthropic,
OpenAI and Jesse Vincent's *superpowers*. [FOUNDATIONS.md](FOUNDATIONS.md) maps every
line to its source. What we added is an **editing** half, because most instruction texts
go wrong while being fixed: each incident adds a rule, until the text is rigid and long.
That half was tested against a no-skill control ([evals/](evals/)).

## What it says, in short
- **Writing:** pick the altitude per part (exact steps for fragile work, goal and reasons for
  judgment work); explain why instead of insisting; keep it short; match the form of the
  guidance to the kind of failure; prefer a few clear examples to a list of edge cases.
- **Editing:** an edit is (1) the line that caused the problem, changed or removed;
  (2) new lines only for uncovered behavior, worded for the whole class of failure;
  (3) the line count before → after.

Read the skill itself: [skills/writing-instructions/SKILL.md](skills/writing-instructions/SKILL.md) (about 40 lines).

## Install

Claude Code, as a plugin:
```
/plugin marketplace add Th0dium/agentic-skills
/plugin install writing-instructions@agentic-skills
```

Or copy the folder by hand (works for any agent that reads `SKILL.md` skills):
```
cp -r skills/writing-instructions ~/.claude/skills/
```

The skill triggers on its own whenever an agent writes or edits instructions.

## Does it work?

A modest yes. In a 5 + 5 test, agents fixed a real misbehaving task brief, with and without
the skill:

| | with skill | without |
|---|---|---|
| lines added (avg) | +8.8 | +10.4 |
| words from the one incident leaked into a general brief | 0/5 | 3/5 |
| removed the line that actually caused the incident | 0/5 | 0/5 |

So it keeps edits smaller and more general, but it does not yet get agents to find and
remove the cause. Full data, prompts and a scoring script: [evals/](evals/).

## Credits

Built on, and grateful to:
- Anthropic: [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices),
  [`skill-creator`](https://github.com/anthropics/skills/tree/main/skills/skill-creator),
  [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices),
  [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Jesse Vincent (obra): [`writing-skills`](https://github.com/obra/superpowers/tree/main/skills/writing-skills) in superpowers
- OpenAI: [`skill-creator`](https://github.com/openai/skills/tree/main/skills/.system/skill-creator)

For *testing* a skill, use Anthropic's `skill-creator`; this one defers to it.

## License

MIT ([LICENSE](../LICENSE)). Quoted sources keep their own licenses; see [FOUNDATIONS.md](FOUNDATIONS.md).
