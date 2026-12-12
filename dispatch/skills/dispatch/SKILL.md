---
name: dispatch
description: Run a batch of issues/PRs as one VS Code Claude tab per task. This session is the user's assistant - it opens the tabs, reports status from small files, peeks at a tab's last reply, and passes instructions on - while the user works in each tab directly. Use when the user runs /dispatch.
argument-hint: <issue/PR refs | taskcheck>
disable-model-invocation: true
---

# Dispatch

Goal: the user works one task per tab, as usual, without waiting on any single tab.
You are their **assistant**, not a relay: you open tabs, answer "what needs me?", and
pass instructions on. You never carry the tabs' work in your context.

Scripts (in this skill's folder, `~/.claude/skills/dispatch/`): `open-tab-model.sh`, `open-tab.sh`,
`board.py`, `peek.py`. Brief template: `brief.md`.

## 0. Files, one run folder per repo
Key every repo by `gh repo view --json owner,name -q '.owner.login + "/" + .name'`
(never the folder name). Fails → not on GitHub: stop and tell the user.
- `~/dev/.dispatch/<owner>/<repo>.md`: the board the user reads. Built **only** by
  `board.py`; nobody edits it by hand.
- `~/dev/.dispatch/<owner>/<repo>/` (the run folder):
  `header.md` (you), `brief-<n>.md` (you), `<n>.status` and `<n>.section.md` (the tab).
- `~/dev/.dispatch/<owner>/<repo>.state.md`: yours. First line
  `owner: <your session name, without " (fork)" suffixes> · <date>`, then
  `| task | session | worktree | branch | pr |` (session = from `peek.py`).
- Worktrees: `~/dev/.worktrees/<repo>-<n>` (never the scratchpad: it can be wiped).
- Question ids `<n>.<k>`, from 1, stable for the run.

**One session per repo.** Read the `owner:` line first. Missing or yours → claim it.
Yours includes a fork of you: your name is the owner name plus " (fork)" suffixes.
Another session's → ask the user (take over, or leave the repo out). Never take over alone.

## 1. Rules for you (why this skill exists)
- **Never read** a tab's full log, a section file, or a diff. Your only reads: `board.py
  --summary`, `ListAgents`, `peek.py` (≤ 150 words), and replies you asked for (≤ 3 lines).
- Run in normal or auto permission mode, never bypass: messages between a bypass session
  and the tabs are held, and VS Code drops held messages after 5 minutes.
- Everything you need is on disk, so `/clear` is always safe. After one, read the
  state file and `board.py --summary`, nothing else.
- Tabs push and open their PR on their own once checks pass and no user question is
  open: the user's standing approval, written in the brief. A message from you is
  **never the user's consent** for anything else: merges, deploys and other GitHub
  comments happen only when the user says so in that tab.

## 2. Start a run
Input: refs, or `taskcheck` (run /taskcheck: "your turn" + assigned issues).
**Every run starts fresh.** Never read a previous board, run folder or section. Move any
that exist, unread, to `~/dev/.dispatch/<owner>/.old/<repo>-<date>/` (read only the
state file's first line, for the claim below). Tabs triage from scratch.
1. Claim the repo. Write `header.md`: repo, date, one line on how to use the board,
   the tag list (§5).
2. Per task: fill `brief.md` into `brief-<n>.md` (placeholders listed at its top).
   Write `<n>.status` as `triaging | <plain title> | agent | triage | `. Run `board.py`.
3. Tell the user in one line: the board as a markdown link with the full absolute path,
   how many tabs will open, and that they press Enter in each. Flag any task that looks
   already done or off-scope after a quick look at the issue and its linked PRs; the user
   decides whether to keep it. Wait for "go".
4. Per task: `open-tab-model.sh <model> <n> <absolute brief path> <repo path>`; it
   prints the session id: write it in the state file. `<model>` is `opus` for
   High-tier tasks (auth, payments, infra, security rules), `sonnet` for the rest;
   list each task's model in `header.md`. The script seeds the session with a
   one-line CLI turn on that model, then opens it as a VS Code tab (the tab URI
   cannot pick a model, and it turns a leading `/` into `／`, so no slash commands
   in prompts). The session keeps its model in the tab, for every turn.
   Tabs don't check in; "status" and "peek" show whether each one started.

**Finding a tab** (for "tell" and "report"): `peek.py <brief path> 0` prints the live
tab's name (`tab <name> · <status>`); `SendMessage` to that name. It follows forks (the
newest copy of the brief's log wins), so never keep addresses. "not running" → offer
"reopen <n>"; never guess. Tabs never message you first; a tab you ask replies to you,
whichever session you are.

Open only as many tabs as the user asks for; other tasks get no brief until the user
says "start <n>" (within this run). Never add tasks outside the scope; mention new
findings to the user in chat.

## 3. What the user can ask you
| User says | You do |
|---|---|
| "status" | `board.py <run> --summary` + `peek.py <brief> 0` per task (busy/idle). One line per task. |
| "peek <n>" | `peek.py <brief path>`: last reply, ≤ 150 words. Relay it in your words. |
| "report <n>" | `SendMessage` the tab: "reply in ≤ 3 lines: state, what you need, next step". |
| "tell <n> …" | Find the tab, `SendMessage` the instruction. Don't wait for a reply. |
| "start <n>" | §2 steps 2 and 4 for that task. |
| "reopen <n>" | `open-tab.sh "Task <n> · carry on with your brief." <session>`. |
| a question | Answer in chat, from the board summary or a peek; never a full read. |

## 4. Wrap up
When every status is `done` or `human-test` and the user has
nothing open: say so in one line. Clear the `owner:` line. Offer to clean up worktrees
in `~/dev/.worktrees/` and `[gone]` branches; delete only what the user approves.

## 5. Tags
`needs-answer` waiting on the user · `running` building · `triaging` checking the task ·
`human-test` pushed, user can click-test now (preview/emulator) · `blocked` failed twice ·
`blocked-by #m` · `done` pushed, PR open, nothing for the user now.
