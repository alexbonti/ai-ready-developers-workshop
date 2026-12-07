#!/usr/bin/env bash
# Regenerate the PDF backups from the HTML decks.
# Requires Chrome or Chromium. Set CHROME_BIN to override the detected binary.
set -euo pipefail
cd "$(dirname "$0")"

CHROME="${CHROME_BIN:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
if [ ! -x "$CHROME" ]; then
  CHROME="$(command -v google-chrome || command -v chromium || command -v chromium-browser || true)"
fi
if [ -z "${CHROME:-}" ] || [ ! -x "$CHROME" ]; then
  echo "Chrome/Chromium not found. Set CHROME_BIN to the browser binary." >&2
  exit 1
fi

mkdir -p export
BASE="file://$(pwd | sed 's/ /%20/g')"

for name in overture session-1 session-2 session-3; do
  "$CHROME" --headless=new --no-sandbox --disable-gpu --hide-scrollbars \
    --no-first-run --user-data-dir="${TMPDIR:-/tmp}/deck-pdf-chrome" \
    --no-pdf-header-footer --virtual-time-budget=4000 \
    --print-to-pdf="export/$name.pdf" \
    "$BASE/$name.html" >/dev/null 2>&1
  echo "wrote export/$name.pdf"
done
