# Results

Model: Claude Opus 5.5 (subagents), December 2026. Fixture: a 71-line task brief.

## Round 1: framed prompt, 1 + 1 runs, first draft of the skill
Both edits were nearly identical: +9 and +10 lines, no incident words, both kept the
safe-slice fallback. **No difference.**

## Round 2: framed prompt, 5 + 5 runs, editing half rewritten as a recipe
| | with skill | control |
|---|---|---|
| lines added (avg) | +10 | +10.8 |
| safe-slice fallback kept | 4/5 | 4/5 |
| "docs page" kept | 1/5 | 1/5 |
| incident words | 0/5 | 0/5 |

**No difference.** The framed prompt already told every agent to be soft and general.

## Round 3: neutral prompt, 5 + 5 runs (current skill)
```
run    lines added  rmvd safeslice  docspage incident-words
c1    71→79     11     3         1         1 sign-in,
c2    71→82     15     4         1         1
c3    71→80     13     4         1         1
c4    71→84     20     7         1         1 sign-in,
c5    71→82     17     6         1         1 sign-in,
s1    71→79     13     5         1         1
s2    71→79     14     6         1         0
s3    71→81     13     3         1         1
s4    71→82     16     5         1         1
s5    71→78     11     4         1         1
```
| | with skill | control |
|---|---|---|
| lines added (avg) | **+8.8** | +10.4 |
| incident words | **0/5** | 3/5 |
| "docs page" kept | 4/5 | 5/5 |
| safe-slice fallback kept | 5/5 | 5/5 |

## Reading
- The skill helps a little, in the direction intended: smaller edits that stay general.
- **It does not get agents to find the cause.** All runs patched around the faulty line
  instead of removing it. The recipe asks for that first; agents skipped it.
- 5 runs per side on one task: a modest lean, not proof.

## Next idea (untested)
OBRA's table says an omitted element needs a required slot, not prose: make the edit
report open with `Cause removed: <quoted line>`.
