#!/usr/bin/env bash
# Build the public attendee repo (github.com/giatinhuynh/taskflow) from the kit.
#
#   commit 1  chore: initial commit   the starter repo, exactly as the bundle holds it
#   commit 2  docs: add workbooks     workbooks/*.md, plus a Read deny rule for workbooks/
#                                     in .claude/settings.json so the agent never reads the
#                                     lab steps while attendees work (verified on Claude Code
#                                     2.1.337: Read and Grep both skip the folder)
#
# Usage: internal/build-attendee-repo.sh <empty-output-dir>
# It never pushes. Review the result, then push it yourself (see facilitator-guide.md).
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
kit="$(cd "$here/.." && pwd)"
out="${1:?usage: build-attendee-repo.sh <empty-output-dir>}"

if [ -e "$out" ] && [ -n "$(ls -A "$out" 2>/dev/null)" ]; then
  echo "refusing: $out exists and is not empty" >&2
  exit 1
fi

git clone --quiet "$here/starter-repo.bundle" "$out"
git -C "$out" remote remove origin

mkdir -p "$out/workbooks"
cp "$kit"/workbooks/*.md "$out/workbooks/"

node -e '
  const fs = require("fs");
  const p = process.argv[1];
  const s = JSON.parse(fs.readFileSync(p, "utf8"));
  if (!s.permissions.deny.includes("Read(workbooks/**)")) s.permissions.deny.push("Read(workbooks/**)");
  fs.writeFileSync(p, JSON.stringify(s, null, 2) + "\n");
' "$out/.claude/settings.json"

# Same identity as commit 1, so the history reads as one author.
git -C "$out" add workbooks .claude/settings.json
GIT_AUTHOR_NAME=taskflow GIT_AUTHOR_EMAIL=dev@taskflow.invalid GIT_COMMITTER_NAME=taskflow GIT_COMMITTER_EMAIL=dev@taskflow.invalid   git -C "$out" commit --quiet -m "docs: add workbooks"

echo "built: $out"
git -C "$out" log --oneline
echo "tracked files: $(git -C "$out" ls-files | wc -l | tr -d ' ')"
