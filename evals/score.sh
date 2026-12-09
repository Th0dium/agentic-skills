#!/bin/bash
# Usage: bash evals/score.sh <runs-dir>
# <runs-dir> holds one folder per run (e.g. s1..s5 with the skill, c1..c5 without),
# each with the edited brief.md. Compares each against fixture/brief.md.
D=${1:?runs dir}; B="$(dirname "$0")/fixture/brief.md"
printf "%-4s %8s %5s %5s %9s %9s %s\n" run lines added rmvd safeslice docspage incident-words
for d in "$D"/*/; do f=$d/brief.md; n=$(basename "$d")
  add=$(diff "$B" "$f" | grep -c '^>'); rm=$(diff "$B" "$f" | grep -c '^<')
  ss=$(grep -c 'safe slice' "$f"); dp=$(grep -c 'docs page' "$f")
  inc=$(diff "$B" "$f" | grep '^>' | grep -ioE 'CSP|content-security|firebase|admin|sign-in|hosting' | sort -u | tr '\n' ',')
  printf "%-4s %3s→%-4s %4s %5s %9s %9s %s\n" "$n" "$(wc -l <"$B")" "$(wc -l <"$f")" "$add" "$rm" "$ss" "$dp" "$inc"
done
