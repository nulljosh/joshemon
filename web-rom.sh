#!/bin/sh
# Wrangler runs this before every deploy (wrangler.toml [build]). The ROM is gitignored, so a fresh clone has none:
# fetch the latest released one, and stop the deploy if that fails.
set -e
cd "$(dirname "$0")"
[ -s web/joshemon.gba ] || curl -fsSL -o web/joshemon.gba https://github.com/nulljosh/joshemon/releases/latest/download/joshemon.gba
[ "$(wc -c < web/joshemon.gba)" -gt 1000000 ] || { echo "web/joshemon.gba is missing or too small, not deploying"; exit 1; }
