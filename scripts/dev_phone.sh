#!/usr/bin/env bash
# Run the site and the photo backend on this computer and open them on a phone over HTTPS.
#
#     scripts/dev_phone.sh            # prints a link to open on your phone; Ctrl-C stops everything
#
# What it does:
#   1. Opens two free Cloudflare quick tunnels (https://<random>.trycloudflare.com), one for the
#      site and one for the backend. Phones allow the in-page camera and location only on HTTPS
#      pages, so a plain http://<mac-ip>:8000 link would not test the photo location check.
#   2. Prepares the local database (backend/.wrangler/) and loads the curated photos into it.
#   3. Starts the Worker (`wrangler dev`) with SITE_URL set to the site's tunnel, for CORS.
#   4. Builds the site into _site_dev/ with its upload form pointed at the backend's tunnel,
#      and serves it.
#
# The phone does not need to be on the same Wi-Fi. Anyone with the random links can use the site
# and send photos to your local backend while this runs. The review page is not exposed: open it on
# this computer at http://localhost:8787/admin (the dev login works only on localhost).
#
# Needs: node 22.12+ with `npm install` done in backend/, python3, and cloudflared
# (`brew install cloudflared`; no Cloudflare account needed). Optional: qrencode, to print a QR code.
#
# Settings (environment variables): SITE_PORT (8000), API_PORT (8787), OUT (_site_dev),
# SKIP_SEED=1 to skip the database step.

set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SITE_PORT="${SITE_PORT:-8000}"
API_PORT="${API_PORT:-8787}"
OUT="${OUT:-$ROOT/_site_dev}"
LOGS="$(mktemp -d "${TMPDIR:-/tmp}/brutal-bentley-dev.XXXXXX")"
export WRANGLER_SEND_METRICS=false
WRANGLER="$ROOT/backend/node_modules/.bin/wrangler"

say() { printf '\033[1m%s\033[0m\n' "$*"; }
die() { printf 'error: %s\n' "$*" >&2; exit 1; }

command -v cloudflared >/dev/null || die "cloudflared is not installed. On a Mac: brew install cloudflared"
command -v node >/dev/null || die "Node.js is not installed (22.12 or later; brew install node)"
command -v python3 >/dev/null || die "python3 is not installed"
[ -x "$WRANGLER" ] || die "run 'npm install' in backend/ first"
for port in "$SITE_PORT" "$API_PORT"; do
  if curl -s -o /dev/null --max-time 1 "http://127.0.0.1:$port/"; then
    die "something is already running on port $port. Stop it, or set SITE_PORT / API_PORT"
  fi
done

PIDS=()
cleanup() {
  trap - EXIT INT TERM
  echo
  say "Stopping..."
  for pid in "${PIDS[@]:-}"; do [ -n "$pid" ] && kill "$pid" 2>/dev/null || true; done
  pkill -TERM -P $$ 2>/dev/null || true
  wait 2>/dev/null || true
  echo "Logs were in $LOGS"
}
trap cleanup EXIT INT TERM

# Wait until a log file contains a pattern; print the first match.
wait_for_log() { # file pattern seconds what
  local i
  for ((i = 0; i < $3; i++)); do
    if grep -Eo "$2" "$1" 2>/dev/null | head -1 | grep .; then return 0; fi
    sleep 1
  done
  die "$4 did not start in $3 s. Log: $1"
}
# Brand-new tunnel names often fail in the computer's own DNS for a while (a lookup made before the
# name existed gets cached as "not found"), so the checks here ask Cloudflare's DNS directly.
# The phone does its own lookup and is not affected.
tcurl() { curl --doh-url https://cloudflare-dns.com/dns-query "$@"; }
wait_for_url() { # url seconds what
  local i
  for ((i = 0; i < $2; i++)); do
    tcurl -sf -o /dev/null --max-time 5 "$1" && return 0
    sleep 2
  done
  die "$3 could not be reached at $1"
}

say "1/4 Opening HTTPS tunnels"
TUNNEL_RE='https://[a-z0-9-]+\.trycloudflare\.com'
cloudflared tunnel --no-autoupdate --url "http://127.0.0.1:$API_PORT" >"$LOGS/tunnel-api.log" 2>&1 &
PIDS+=($!)
cloudflared tunnel --no-autoupdate --url "http://127.0.0.1:$SITE_PORT" >"$LOGS/tunnel-site.log" 2>&1 &
PIDS+=($!)
API_URL="$(wait_for_log "$LOGS/tunnel-api.log" "$TUNNEL_RE" 40 "Backend tunnel")"
SITE_URL="$(wait_for_log "$LOGS/tunnel-site.log" "$TUNNEL_RE" 40 "Site tunnel")"
echo "   backend $API_URL"
echo "   site    $SITE_URL"

say "2/4 Preparing the local database"
cd "$ROOT/backend"
[ -f .dev.vars ] || { cp .dev.vars.example .dev.vars; echo "   made backend/.dev.vars from the example"; }
if [ "${SKIP_SEED:-}" != "1" ]; then
  "$WRANGLER" d1 execute bentley-photos --local --file=schema.sql >"$LOGS/db-init.log" 2>&1 \
    || die "creating the local database failed. Log: $LOGS/db-init.log"
  (cd "$ROOT" && python3 scripts/photos_seed.py --push --local) >"$LOGS/seed.log" 2>&1 \
    || die "loading the curated photos failed. Log: $LOGS/seed.log"
  tail -1 "$LOGS/seed.log" | sed 's/^/   /'
fi

say "3/4 Starting the backend"
# 127.0.0.1, not localhost: on some Macs localhost resolves to ::1 first and wrangler reports it busy.
"$WRANGLER" dev --ip 127.0.0.1 --port "$API_PORT" --var "SITE_URL:$SITE_URL/" >"$LOGS/wrangler.log" 2>&1 &
PIDS+=($!)
wait_for_log "$LOGS/wrangler.log" "Ready on" 60 "The backend" >/dev/null
# Quick tunnels can take a few seconds before their name resolves.
wait_for_url "$API_URL/library.json" 60 "The backend tunnel"
# Read the library through the tunnel, so visitor photo links point at it, not at 127.0.0.1.
tcurl -sf --max-time 30 "$API_URL/library.json" -o "$LOGS/library.json" || die "could not read $API_URL/library.json"

say "4/4 Building and serving the site"
cd "$ROOT"
UPLOAD_ENDPOINT="$API_URL" PHOTO_LIBRARY="$LOGS/library.json" python3 site/build.py "$OUT" >"$LOGS/build.log" 2>&1 \
  || die "the site build failed. Log: $LOGS/build.log"
grep -E "^(Photo library|Built)" "$LOGS/build.log" | sed 's/^/   /'
python3 -m http.server --bind 127.0.0.1 --directory "$OUT" "$SITE_PORT" >"$LOGS/http.log" 2>&1 &
PIDS+=($!)
wait_for_url "$SITE_URL/" 60 "The site tunnel"

echo
say "Open this on your phone:"
echo "   $SITE_URL/"
echo
echo "   A building page with the upload form: $SITE_URL/buildings/105-t-l-robertson-library/"
if command -v qrencode >/dev/null; then qrencode -t ANSIUTF8 "$SITE_URL/"; fi
echo "   Review photos on this computer:       http://localhost:$API_PORT/admin"
echo "   Logs: $LOGS"
echo
echo "The links change every run. Edits to backend/src reload by themselves; after editing the site,"
echo "stop this (Ctrl-C) and run it again to rebuild. Press Ctrl-C to stop."
wait
