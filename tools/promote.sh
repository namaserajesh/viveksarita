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
# The commit's own check runs. `gh run list --commit` returned nothing for a passed push run on 4ff0b9b and kept
# returning nothing (measured 2026-12-02), so the gate reads the commit's check-runs. Every run of the "checks" job
# (checks.yml) from GitHub Actions on this commit must have passed, and there must be at least one.
state=$(gh api "repos/{owner}/{repo}/commits/$sha/check-runs" --jq '[.check_runs[] | select(.name == "checks" and .app.slug == "github-actions")]
  | if length == 0 then "none" elif all(.status == "completed" and .conclusion == "success") then "completed success"
    else (map("\(.status) \(.conclusion)") | join(", ")) end')
[ "$state" = "completed success" ] || { echo "promote: the checks job on $sha is '$state', not a pass" >&2; exit 1; }
git push origin "$sha:refs/heads/live"
echo "promote: live = $sha"
