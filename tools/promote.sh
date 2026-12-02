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
# The commit's own check runs: `gh run list --commit` can miss a run for minutes after it finished (measured
# 2026-12-02 on 4ff0b9b), while the commit's check-runs list it at once. The job is named "checks" (checks.yml).
repo=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
state=$(gh api "repos/$repo/commits/$sha/check-runs" --jq '[.check_runs[] | select(.name == "checks")][0] | "\(.status) \(.conclusion)"')
[ "$state" = "completed success" ] || { echo "promote: the checks job on $sha is '$state', not a pass" >&2; exit 1; }
git push origin "$sha:refs/heads/live"
echo "promote: live = $sha"
