#!/usr/bin/env python3
"""Print the session id, live tab name and last reply of the tab started from a brief.

Usage: peek.py <absolute brief path> [max words, default 150; 0 = no reply]
Finds the newest log whose first user message names the brief (a fork copies that
message, so the newest copy wins), then the running tab for that session.
"""
import glob
import json
import os
import sys
import time

brief = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 150


def text_of(content):
    if isinstance(content, str):
        return content
    return " ".join(c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") == "text")


def first_user_text(path):
    with open(path) as f:
        for line in f:
            d = json.loads(line)
            if d.get("type") == "user":
                return text_of(d["message"].get("content", ""))
    return ""


def live_tab(session):
    """Name and status of the running tab for this session, from ~/.claude/sessions/."""
    for p in glob.glob(os.path.expanduser("~/.claude/sessions/*.json")):
        try:
            d = json.load(open(p))
            if d.get("sessionId") != session:
                continue
            os.kill(d["pid"], 0)
            return f"tab {d.get('name')} · {d.get('status', '?')}"
        except (OSError, ValueError, KeyError):
            continue
    return "tab not running (reopen with the session id)"


logs = [p for p in glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl"))
        if time.time() - os.path.getmtime(p) < 14 * 86400]
for path in sorted(logs, key=os.path.getmtime, reverse=True):
    if brief not in first_user_text(path):
        continue
    last = ""
    with open(path) as f:
        for line in f:
            d = json.loads(line)
            if d.get("type") == "assistant":
                last = text_of(d["message"].get("content", "")) or last
    words = last.split()
    session = os.path.basename(path)[:-6]
    age = int((time.time() - os.path.getmtime(path)) / 60)
    print(f"session {session} · last activity {age} min ago")
    print(live_tab(session))
    if limit:
        print(" ".join(words[:limit]) + (" …" if len(words) > limit else ""))
    sys.exit()
print("no tab found for this brief")
sys.exit(1)
