#!/usr/bin/env bash
# Build the managers' template repo (suggested: github.com/giatinhuynh/taskflow-managers) from the
# kit's last commit. Never the engineer repo: that one is internal/build-public-repo.sh.
#
#   main                    commit 1  chore: initial commit   managers/starter-repo/
#                           commit 2  docs: add the workbook  managers/workbooks/*.md, plus a Read
#                                     deny rule for workbooks/ so the agent never reads them
#   demo/foundations        only with DEMO=1: main without .claude/skills/ (videos F1-F4)
#   demo/bloated-agents     only with DEMO=1: main with the old teaching AGENTS.md (F7a, F7b)
#
# The published repo has main only; the demo branches are for re-recording Foundations in a
# local copy.
#
# Fixed authors and dates: the same kit commit always builds the same hashes. It reads committed
# files only: commit your changes first.
#
# Usage: managers/build-repo.sh <empty-output-dir>
# It never pushes. Review the result, then push it yourself.
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
out="${1:?usage: build-repo.sh <empty-output-dir>}"

if [ -e "$out" ] && [ -n "$(ls -A "$out" 2>/dev/null)" ]; then
  echo "refusing: $out exists and is not empty" >&2
  exit 1
fi

root="$(git -C "$here" rev-parse --show-toplevel)"
pre="$(git -C "$here" rev-parse --show-prefix)"
pre="${pre%/}"
if [ -n "$(git -C "$root" status --porcelain -- "$pre")" ]; then
  echo "warning: uncommitted changes in $pre/ are not in this build" >&2
fi

export GIT_AUTHOR_NAME=taskflow GIT_AUTHOR_EMAIL=dev@taskflow.invalid
export GIT_COMMITTER_NAME=taskflow GIT_COMMITTER_EMAIL=dev@taskflow.invalid
export GIT_AUTHOR_DATE="2026-12-11T09:00:00+11:00" GIT_COMMITTER_DATE="2026-12-11T09:00:00+11:00"

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git -C "$root" archive HEAD "$pre" | tar -x -C "$tmp"
src="$tmp/$pre"

mkdir -p "$out"
git -C "$out" init --quiet -b main
git -C "$out" config core.autocrlf false
cp -R "$src/starter-repo/." "$out/"
git -C "$out" add -A
git -C "$out" ls-files -- '*.sh' | while read -r f; do git -C "$out" update-index --chmod=+x -- "$f"; done
git -C "$out" commit --quiet -m "chore: initial commit"

if ls "$src"/workbooks/*.md >/dev/null 2>&1; then
  mkdir -p "$out/workbooks"
  cp "$src"/workbooks/*.md "$out/workbooks/"
  node -e '
    const fs = require("fs");
    const p = process.argv[1];
    const s = JSON.parse(fs.readFileSync(p, "utf8"));
    if (!s.permissions.deny.includes("Read(workbooks/**)")) s.permissions.deny.push("Read(workbooks/**)");
    fs.writeFileSync(p, JSON.stringify(s, null, 2) + "\n");
  ' "$out/.claude/settings.json"
  git -C "$out" add workbooks .claude/settings.json
  git -C "$out" commit --quiet -m "docs: add the workbook"
else
  echo "warning: no workbooks in $pre/workbooks/; main has no workbook" >&2
fi

if [ "${DEMO:-0}" = 1 ]; then
git -C "$out" switch --quiet -c demo/foundations
git -C "$out" rm --quiet -r .claude/skills
git -C "$out" commit --quiet -m "chore: no skills on this branch"

git -C "$out" switch --quiet -c demo/bloated-agents main
cp "$src/demo/bloated-AGENTS.md" "$out/AGENTS.md"
git -C "$out" add AGENTS.md
git -C "$out" commit --quiet -m "docs: agent guide"

git -C "$out" switch --quiet main
fi
echo "built: $out"
for b in $(git -C "$out" for-each-ref --format='%(refname:short)' refs/heads); do echo "$b: $(git -C "$out" log --oneline -1 "$b")"; done
echo "tracked files on main: $(git -C "$out" ls-files | wc -l | tr -d ' ')"
