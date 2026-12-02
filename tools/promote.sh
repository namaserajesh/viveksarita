#!/usr/bin/env bash
# Moves the production branch `live` to a commit of main whose CI run passed, and only by fast-forward, so nothing
# reaches viveksarita.com without the full checks (Cloudflare Pages deploys whatever `live` points at once it builds).
#   tools/promote.sh            promote origin/main's head
#   tools/promote.sh <sha>      promote that main commit
set -euo pipefail
git fetch --quiet origin main live 2>/dev/null || git fetch --quiet origin main
sha=$(git rev-parse "${1:-origin/main}")
git merge-base --is-ancestor "$sha" origin/main || { echo "promote: $sha is not on main" >&2; exit 1; }
if git rev-parse --verify --quiet origin/live >/dev/null; then
  git merge-base --is-ancestor origin/live "$sha" || { echo "promote: live is not behind $sha (no fast-forward)" >&2; exit 1; }
fi
state=$(gh run list --workflow checks.yml --commit "$sha" --json conclusion,status --jq '.[0] | "\(.status) \(.conclusion)"')
[ "$state" = "completed success" ] || { echo "promote: the Checks run on $sha is '$state', not a pass" >&2; exit 1; }
git push origin "$sha:refs/heads/live"
echo "promote: live = $sha"
