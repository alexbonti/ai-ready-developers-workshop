#!/usr/bin/env bash
# Build the public attendee repo (github.com/giatinhuynh/taskflow) from the kit's last commit.
#
#   commit 1  chore: initial commit   workshop/starter-repo/, as committed in the kit
#   commit 2  docs: add workbooks     workbooks/*.md, plus a Read deny rule for workbooks/
#                                     in .claude/settings.json so the agent never reads the
#                                     lab steps while attendees work (verified on Claude Code
#                                     2.1.337: Read and Grep both skip the folder)
#
#   branch solutions                  Module 2 answers on top of main, one commit per lab, from
#                                     workshop/solutions/lab-*.
#
# Every commit has a fixed author, committer and date, so the same kit commit always builds the
# same hashes. It reads committed files only: commit your changes first.
#
# Usage: internal/build-public-repo.sh <empty-output-dir>
# It never pushes. Review the result, then push it yourself.
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
kit="$(cd "$here/.." && pwd)"
out="${1:?usage: build-public-repo.sh <empty-output-dir>}"

if [ -e "$out" ] && [ -n "$(ls -A "$out" 2>/dev/null)" ]; then
  echo "refusing: $out exists and is not empty" >&2
  exit 1
fi

root="$(git -C "$kit" rev-parse --show-toplevel)"
pre="$(git -C "$kit" rev-parse --show-prefix)"      # e.g. workshop/
if [ -n "$(git -C "$root" status --porcelain -- "${pre}starter-repo" "${pre}workbooks" "${pre}solutions")" ]; then
  echo "warning: uncommitted changes in starter-repo/, workbooks/ or solutions/ are not in this build" >&2
fi

export GIT_AUTHOR_NAME=taskflow GIT_AUTHOR_EMAIL=dev@taskflow.invalid
export GIT_COMMITTER_NAME=taskflow GIT_COMMITTER_EMAIL=dev@taskflow.invalid
export GIT_AUTHOR_DATE="2026-12-07T20:51:08+11:00" GIT_COMMITTER_DATE="2026-12-07T20:51:08+11:00"

src="$(mktemp -d)"
trap 'rm -rf "$src"' EXIT
git -C "$root" archive HEAD "${pre}starter-repo" "${pre}workbooks" "${pre}solutions" | tar -x -C "$src"
src="$src/${pre%/}"

mkdir -p "$out"
git -C "$out" init --quiet -b main
git -C "$out" config core.autocrlf false
cp -R "$src/starter-repo/." "$out/"
git -C "$out" add -A
# Keep the kit's executable bits (a Windows checkout loses them).
git -C "$root" ls-tree -r HEAD -- "${pre}starter-repo" | awk '$1 == "100755" {print $4}' |
  while read -r f; do git -C "$out" update-index --chmod=+x -- "${f#"${pre}starter-repo/"}"; done
git -C "$out" commit --quiet -m "chore: initial commit"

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
git -C "$out" commit --quiet -m "docs: add workbooks"

# Branch "solutions": Module 2 lab answers on top of main, one commit each, from workshop/solutions/.
sol="$src/solutions"
git -C "$out" switch --quiet -c solutions
cp "$sol/lab-2.2-glossary.md" "$out/GLOSSARY.md"
cp "$sol/lab-2.2-adr-0003-saved-filters-are-shared.md" "$out/docs/adr/0003-saved-filters-are-shared.md"
git -C "$out" add GLOSSARY.md docs/adr
git -C "$out" commit --quiet -m "docs: glossary and ADR for saved filters (Lab 2.2)"
git -C "$out" apply "$sol/lab-2.4-slice.patch"
git -C "$out" add -A
git -C "$out" commit --quiet -m "feat(filters): save a filter and apply it with GET /tasks?filter=<id> (Lab 2.4)"
mkdir -p "$out/.claude/agents"
cp "$sol/lab-2.5-reviewer.md" "$out/.claude/agents/reviewer.md"
git -C "$out" add .claude/agents/reviewer.md
git -C "$out" commit --quiet -m "chore: add the reviewer subagent (Lab 2.5)"
mkdir -p "$out/proof"
cp "$sol/lab-2.6-proof-report.html" "$out/proof/report.html"
git -C "$out" add -f proof/report.html
git -C "$out" commit --quiet -m "docs: sample proof report for the slice (Lab 2.6)"
node -e '
  const fs = require("fs");
  const p = process.argv[1];
  const s = JSON.parse(fs.readFileSync(p, "utf8"));
  s.permissions.deny.push("Bash(git reset --hard:*)");
  s.hooks = { Stop: [ { hooks: [ { type: "command", command: "npm run check >&2 || exit 2" } ] } ] };
  fs.writeFileSync(p, JSON.stringify(s, null, 2) + "\n");
' "$out/.claude/settings.json"
git -C "$out" add .claude/settings.json
git -C "$out" commit --quiet -m "chore: deny rule and Stop hook (Lab 2.7)"
git -C "$out" switch --quiet main

echo "built: $out"
echo "solutions branch:"
git -C "$out" log --oneline main..solutions
git -C "$out" log --oneline
echo "tracked files: $(git -C "$out" ls-files | wc -l | tr -d ' ')"
