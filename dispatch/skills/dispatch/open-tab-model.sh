#!/usr/bin/env bash
# Open a dispatch tab in VS Code on a chosen model.
# The VS Code URI can't pick a model, but a session keeps the model it started on:
# a one-line CLI turn creates the session on <model>, then the tab opens that session.
# Usage: open-tab-model.sh <model> <n> <absolute brief path> <repo path>
# Prints the session id.
set -euo pipefail
model=$1 n=$2 brief=$3 repo=$4
sid=$(cat /proc/sys/kernel/random/uuid)
(cd "$repo" && timeout 120 claude -p --model "$model" --name "Task $n" \
  --session-id "$sid" "Reply only: ready." </dev/null >/dev/null)
"$(dirname "$0")/open-tab.sh" "Task $n · read $brief and follow it." "$sid"
echo "$sid"
