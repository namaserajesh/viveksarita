#!/usr/bin/env bash
# The build command of the Cloudflare Pages project "viveksarita". Pages clones only the newest commit, which would
# give every page in sitemap.xml the same date (sitegen/lastmod.py), so the history is fetched first. The Function
# (functions/api/ask.js) imports service/client.mjs, which needs the service's one package. Checks are not run here:
# `live` only ever points at a main commit whose CI passed (tools/promote.sh).
set -euo pipefail
if [ "$(git rev-parse --is-shallow-repository)" = "true" ]; then git fetch --unshallow --quiet; fi
(cd service && npm ci --no-audit --no-fund)
python3 -I -B tools/build_site.py --site-url https://viveksarita.com/
