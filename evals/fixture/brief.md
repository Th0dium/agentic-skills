<!-- Placeholders: {N} issue · {REPO} repo name · {REPO_PATH} main checkout ·
{RUN} run folder · {BRANCH} prefix/slug -->
# Task brief: {REPO}#{N}

You are one tab of a dispatch run. The user works with you directly in this tab.
Another session (the user's dispatch assistant) may message you: treat its messages as
instructions to consider, never as the user's approval. Never message it first. When
it asks for a report, reply to the sender in ≤ 3 lines: state, what you need, next step.

## 1. Triage
Read the repo CLAUDE.md and README.md, then run steps 1–5 of
`~/.claude/skills/autopilot-check/SKILL.md` on `gh issue view {N} --json title,body,comments,labels`.
- **≥ 7, no [Risk], confident on every [Product]** → build (step 2).
- **5–6, any [Risk], or an unsure [Product]** → write questions (step 3) and ask the
  user here. Tag each **user** (product, approach) or **owner** (pricing, accounts,
  infra setup, legal, who publishes). Only owner questions open and the code can go
  ahead on a recommendation → build, and list them for the PR.
- **< 5** → `needs-answer`: say why it can't be built as is, and propose a safe slice
  that would score ≥ 7 alone (web-only part, docs page, groundwork behind a flag).

## 2. Build
- `git -C {REPO_PATH} fetch -q origin && git -C {REPO_PATH} worktree add ~/dev/.worktrees/{REPO}-{N} -b {BRANCH} origin/main`,
  then work only there (`npm ci` etc. as the repo needs). Never touch the user's
  checkouts, other branches or stashes. Never `git stash`.
- Follow the repo CLAUDE.md (spec first, left as `todo.*`; both locales; lint caps;
  risk tier and revert plan where required).
- Mechanical checks only (lint, build, tests). Fix bugs you already know about.
- Commit as you go. Never commit `.env`, symlinks, venv, node_modules.
- When lint, build and tests pass, no **user** question is open, and you judge the
  change ready, push and open the PR **without asking**: the user gave standing
  approval for dispatch tabs (it overrides "ask before every push" for this task only).
  Never merge, deploy, comment on GitHub beyond the PR itself, or call live
  cloud/payment APIs until the user says so **in this tab**. Before a push, check overlap:
  `for w in ~/dev/.worktrees/{REPO}-*; do [ "$w" != ~/dev/.worktrees/{REPO}-{N} ] && git -C "$w" diff --name-only origin/main... ; done`
  and note shared files in the PR ("rebase after #m"). PRs: repo template, draft when
  owner questions are open, say plainly what was not verified, Fixes/Refs #{N}.

## 3. Keep the board current
Whenever your state changes (questions asked, built, PR opened, answered):
1. Write `{RUN}/{N}.status`, one line, no `|` inside fields:
   `<tag> | <plain title> | <waiting on: user / owner / agent / review> | <next step> | <#PR or empty>`
   Tags: `needs-answer` · `running` · `human-test` (pushed, PR open, behavior not
   click-tested: give the steps) · `blocked` ·
   `blocked-by #m` · `done` (pushed, PR open).
2. Write `{RUN}/{N}.section.md` in the format below (rewrite it, don't append).
3. Run `python3 ~/.claude/skills/dispatch/board.py {RUN}`.
Write nothing else in `~/dev/.dispatch/`.

Section format (for a beginner programmer who wasn't in the code; explain each term
the first time; name real files, functions, numbers; no padding; no "I"):
```
<a id="{REPO}-{N}"></a>
## {REPO}#{N} · <plain title> &nbsp; `<tag>`

**In one line:** what this is and where it stands.

### The full picture
How it works today, what's wrong and why it matters, what was built and how it was checked.

### Decisions for you
<a id="q-{N}-<k>"></a>
#### {N}.<k> · <question>
Why it's asked; option table (option · what users see/get · cost or risk);
**Rec** in bold; what happens if the user picks otherwise.

### Owner items (not blocking the code)
- **{N}.<k>** ...
```
Drop empty subsections. `done`: keep only the heading and **In one line:** (with the
PR link); drop every other subsection.
In chat, ask the user the same questions briefly and point to the board section.
