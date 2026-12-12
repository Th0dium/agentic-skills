# agentic-skills

Agent skills I use every day with Claude Code, one folder per skill.

| Skill | What it does |
|---|---|
| [writing-instructions](writing-instructions/) | How to write and edit instructions other agents follow: prompts, `CLAUDE.md`, skills, task briefs. Built on Anthropic's, OpenAI's and obra's published guidance, with evals. |
| [dispatch](dispatch/) | Run a batch of GitHub issues as one VS Code Claude tab per task, each on the model it needs, while one assistant session keeps a status board. |

## Install

Claude Code, as a plugin (writing-instructions):
```
/plugin marketplace add Th0dium/agentic-skills
/plugin install writing-instructions@agentic-skills
```

Or copy a skill folder by hand (works for any agent that reads `SKILL.md` skills):
```
cp -r writing-instructions/skills/writing-instructions ~/.claude/skills/
cp -r dispatch/skills/dispatch ~/.claude/skills/
```

dispatch installs by copy only: its scripts expect to live in `~/.claude/skills/dispatch/`.

## License

MIT, see [LICENSE](LICENSE).
