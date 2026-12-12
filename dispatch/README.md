# dispatch

A Claude Code skill for working through several GitHub issues at once. One session acts
as your assistant: it writes a brief per issue, opens **one VS Code Claude tab per task**,
and keeps a markdown status board. You work in each tab as usual; the assistant answers
"what needs me?" without reading the tabs' work into its own context.

Read the skill: [skills/dispatch/SKILL.md](skills/dispatch/SKILL.md).

## How it works
- `brief.md`: the template each tab follows (triage, build in its own git worktree,
  push and open a PR, keep its board row current). Never merges or deploys.
- `open-tab-model.sh`: opens a tab **on a chosen model**. The VS Code URI can't pick a
  model, but a session keeps the model it started on, so the script first runs a
  one-line `claude -p --model <model>` turn, then opens that session as a tab.
  High-risk tasks (auth, payments, infra, security rules) get Opus, the rest Sonnet.
- `open-tab.sh`: opens a tab with a prefilled prompt, or reopens a session.
- `board.py`: rebuilds the board from each tab's one-line status file.
- `peek.py`: finds a task's live tab and prints its last reply (capped at 150 words).

## Requirements
- Claude Code CLI and the VS Code extension; `gh`; `python3`.
- Windows with WSL: `open-tab.sh` opens the `vscode://` link through `powershell.exe`.
  On macOS or Linux, swap that line for `open` or `xdg-open`.
- Paths are fixed: the skill in `~/.claude/skills/dispatch/`, runs in `~/dev/.dispatch/`,
  worktrees in `~/dev/.worktrees/`.
- The brief's triage step calls an `autopilot-check` skill and the `taskcheck` input
  calls a `/taskcheck` skill. Neither is in this repo yet: drop those lines or bring
  your own.

## Install
```
cp -r skills/dispatch ~/.claude/skills/
```
Then run `/dispatch <issue numbers>` in a Claude Code session inside the repo.
