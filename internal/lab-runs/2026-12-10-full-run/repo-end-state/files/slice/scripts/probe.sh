#!/usr/bin/env bash
# Report local repo state at session start. Read-only: changes nothing, never fetches.
#   - changed files (staged, unstaged, untracked)
#   - each local branch and whether it is on a remote
#   - stashes
#   - whether port 4310 (the dev server) is in use
# Anything it cannot check goes in the "Could not check" list at the end.
# Always exits 0 so it never blocks a session.
set -uo pipefail

could_not=()

if ! root=$(git rev-parse --show-toplevel 2>/dev/null); then
  echo "== probe =="
  echo "Could not check:"
  echo "  - git state: not inside a git repository (or git is missing)"
  echo "  - port 4310: skipped"
  exit 0
fi
cd "$root" || exit 0

echo "== probe: $(basename "$root") on $(git branch --show-current 2>/dev/null || echo '?') =="

# 1. Changed files
echo
echo "Changed files:"
if status=$(git status --porcelain=v1 --untracked-files=all 2>/dev/null); then
  if [ -n "$status" ]; then
    printf '%s\n' "$status" | sed 's/^/  /'
  else
    echo "  (none)"
  fi
else
  echo "  (unknown)"
  could_not+=("changed files: git status failed")
fi

# 2. Branches and whether each is on a remote.
# Uses the remote-tracking refs already on disk; it does not fetch, so they may be stale.
echo
echo "Branches:"
remotes=$(git remote 2>/dev/null)
if branches=$(git for-each-ref --format='%(refname:short)' refs/heads 2>/dev/null); then
  if [ -z "$branches" ]; then
    echo "  (none)"
  fi
  while IFS= read -r b; do
    [ -z "$b" ] && continue
    where=""
    if [ -z "$remotes" ]; then
      where="not on a remote (no remotes configured)"
    else
      upstream=$(git rev-parse --abbrev-ref --symbolic-full-name "$b@{upstream}" 2>/dev/null || true)
      if [ -n "$upstream" ] && git show-ref --verify --quiet "refs/remotes/$upstream"; then
        ahead=$(git rev-list --count "$upstream..$b" 2>/dev/null || echo "?")
        where="on remote as $upstream"
        [ "$ahead" != "0" ] && where="$where ($ahead commit(s) not pushed)"
      else
        for r in $remotes; do
          if git show-ref --verify --quiet "refs/remotes/$r/$b"; then
            where="on remote as $r/$b (no upstream set)"
            break
          fi
        done
        [ -z "$where" ] && where="NOT on any remote"
      fi
    fi
    echo "  $b: $where"
  done <<< "$branches"
  [ -n "$remotes" ] && could_not+=("remote freshness: remote-tracking refs were not fetched, so branch status may be stale")
else
  echo "  (unknown)"
  could_not+=("branches: git for-each-ref failed")
fi

# 3. Stashes
echo
echo "Stashes:"
if stashes=$(git stash list 2>/dev/null); then
  if [ -n "$stashes" ]; then
    printf '%s\n' "$stashes" | sed 's/^/  /'
  else
    echo "  (none)"
  fi
else
  echo "  (unknown)"
  could_not+=("stashes: git stash list failed")
fi

# 4. Port 4310. Try a TCP connect with node (works on every OS this repo runs on),
# then fall back to lsof / ss / netstat.
echo
port=4310
port_state=""
if command -v node >/dev/null 2>&1; then
  port_state=$(node -e '
    const s = require("node:net").connect({ host: "127.0.0.1", port: Number(process.argv[1]) });
    const done = (v) => { console.log(v); s.destroy(); process.exit(0); };
    s.setTimeout(1000, () => done("unknown"));
    s.on("connect", () => done("in use"));
    s.on("error", (e) => done(e.code === "ECONNREFUSED" ? "free" : "unknown"));
  ' "$port" 2>/dev/null)
fi
if [ "$port_state" != "in use" ] && [ "$port_state" != "free" ]; then
  port_state=""
  if command -v lsof >/dev/null 2>&1; then
    if lsof -nP -iTCP:"$port" -sTCP:LISTEN >/dev/null 2>&1; then port_state="in use"; else port_state="free"; fi
  elif command -v ss >/dev/null 2>&1; then
    if ss -ltn 2>/dev/null | grep -qE "[:.]$port\b"; then port_state="in use"; else port_state="free"; fi
  elif command -v netstat >/dev/null 2>&1; then
    if netstat -an 2>/dev/null | grep -iE "listen" | grep -qE "[:.]$port\b"; then port_state="in use"; else port_state="free"; fi
  fi
fi
if [ -n "$port_state" ]; then
  echo "Port $port: $port_state"
else
  echo "Port $port: unknown"
  could_not+=("port $port: no node, lsof, ss or netstat available, or the check timed out")
fi

# 5. What could not be checked
echo
echo "Could not check:"
if [ ${#could_not[@]} -eq 0 ]; then
  echo "  (none)"
else
  for item in "${could_not[@]}"; do echo "  - $item"; done
fi

exit 0
