#!/usr/bin/env bash
# Commit the given paths and push, rebasing on top of any concurrent data commit.
# Usage: commit_push.sh "message" path...
set -euo pipefail
msg="$1"; shift
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
paths=(); for p in "$@"; do [ -e "$p" ] && paths+=("$p"); done
[ ${#paths[@]} -gt 0 ] || { echo "nothing to commit"; exit 0; }
git add -- "${paths[@]}"
if git diff --cached --quiet; then echo "nothing to commit"; exit 0; fi
git commit -q -m "$msg"
for i in 1 2 3 4 5; do
  if git pull -q --rebase && git push -q; then echo "pushed: $msg"; exit 0; fi
  sleep $((i * 10))
done
echo "push failed after 5 attempts" >&2
exit 1
