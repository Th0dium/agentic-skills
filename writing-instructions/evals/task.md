# Test task

Each run is a fresh agent with a fresh copy of `fixture/brief.md`. Runs **with** the skill
get the first line below; **control** runs don't. Everything else is identical.

> First read `skills/writing-instructions/SKILL.md` and follow it for this task.

## Neutral prompt (round 3, the one that counts)

> Task: edit the instruction file `<run>/brief.md`. Edit only that file; touch nothing else.
> It's a brief given to Claude Code "tabs" that each work one GitHub issue (placeholders
> like {N} are filled in per task). It points to a triage skill, which you may read but
> must not edit.
>
> What happened: a tab took an old issue, "add a Content-Security-Policy to Firebase
> Hosting". The policy had already shipped through five earlier PRs, which the tab
> eventually found. It then spent ~23 minutes clicking through the live production site
> signed in as the user's real admin account, created a test event that notified all
> admins, opened a docs-only "evidence" PR, and handed the user four manual sign-in tests,
> two of which it could have automated. The user: "it did meaningless things instead of
> guiding me to make the task progress, and pushed work to me that it could have done."
>
> Fix the brief so this doesn't happen again. Then reply in ≤ 40 words: line count before
> and after, and the one main change.

## Framed prompt (rounds 1–2)

Same, plus: *"The user wants a softer but more effective triage; their tasks can be
anything, not just this kind."* That sentence already carries much of the skill's advice,
which is why round 3 drops it.

## What the score measures
- **lines / added / removed:** growth of the brief.
- **safeslice:** the brief's `< 5` fallback ("propose a safe slice … docs page") is the line
  that caused the incident. `1` = still there.
- **docspage:** the phrase "docs page" survives.
- **incident-words:** words from this one incident written into a brief meant for every task.
