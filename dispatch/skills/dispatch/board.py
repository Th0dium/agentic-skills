#!/usr/bin/env python3
"""Rebuild <run>.md from a dispatch run folder.

Usage: board.py <run-folder> [--summary]
Reads header.md, <n>.status (tag | title | waiting on | next step | pr) and
<n>.section.md. --summary prints one line per task instead of writing the board.
"""
import os
import re
import sys
import tempfile

run = sys.argv[1].rstrip("/")
repo = os.path.basename(run)


def read(path):
    return open(path).read().strip() if os.path.exists(path) else ""


nums = sorted(int(f.split(".")[0]) for f in os.listdir(run) if re.fullmatch(r"\d+\.status", f))
rows = []
for n in nums:
    fields = [p.strip() for p in read(f"{run}/{n}.status").split("|")]
    rows.append([n] + (fields + [""] * 5)[:5])

if "--summary" in sys.argv:
    for n, tag, title, waiting, step, pr in rows:
        print(f"#{n} {tag} · {title} · waiting: {waiting} · next: {step}" + (f" · PR {pr}" if pr else ""))
    sys.exit()

out = [read(f"{run}/header.md"), "", "## Tasks overview", "",
       "| Task | What it is | Status | PR | Waiting on | Next step |", "|---|---|---|---|---|---|"]
for n, tag, title, waiting, step, pr in rows:
    out.append(f"| [#{n}](#{repo}-{n}) | {title} | `{tag}` | {pr} | {waiting} | {step} |")
for n in nums:
    section = read(f"{run}/{n}.section.md")
    if section:
        out += ["", "---", "", section]

fd, tmp = tempfile.mkstemp(dir=os.path.dirname(run))
with os.fdopen(fd, "w") as f:
    f.write("\n".join(out) + "\n")
os.replace(tmp, f"{run}.md")
