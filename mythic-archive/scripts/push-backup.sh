#!/bin/bash
# Commit everything and push to GitHub.
# The agent runs this after every batch — no batch is "done" until this passes.
# Works in both setups: a standalone mythic-archive repo (.git here), or the
# project folder inside the hyperframes checkout (pushes the current branch;
# image binaries stay ignored there and live in Drive + the private repo).
set -eu
cd "$(dirname "$0")/.."
git add -A
git add ../.gitignore 2>/dev/null || true
if git diff --cached --quiet; then
  echo "nothing to push"
  exit 0
fi
git commit -q -m "backup $(date -u +%Y-%m-%d-%H%M)"
BRANCH=$(git branch --show-current)
git push -q origin "$BRANCH"
echo "pushed to GitHub ($BRANCH)"
