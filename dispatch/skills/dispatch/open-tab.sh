#!/usr/bin/env bash
# Open a Claude Code tab in VS Code (WSL) with a pre-filled, unsent prompt.
# Usage: open-tab.sh "<prompt>" [session-id to reopen]
set -euo pipefail
q=$(python3 -c 'import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1], safe=""))' "$1")
url="vscode://anthropic.claude-code/open?prompt=$q${2:+&session=$2}"
powershell.exe -NoProfile -Command "Start-Process '$url'"
