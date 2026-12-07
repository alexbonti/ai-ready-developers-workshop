#!/usr/bin/env bash
# Rebuild workshop/starter-repo/.git from the bundle that travels with the kit repo.
# Git cannot track a nested repository, so the one-commit history is shipped as a bundle.
# Run once after cloning the kit; it is idempotent and leaves the working tree clean.
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
kit="$(cd "$here/../.." && pwd)"
repo="$kit/workshop/starter-repo"
bundle="$here/starter-repo.bundle"

if [ -d "$repo/.git" ]; then
  echo "starter-repo already has a .git directory: $(git -C "$repo" log --oneline -1)"
  exit 0
fi

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git clone --quiet "$bundle" "$tmp/repo"
mv "$tmp/repo/.git" "$repo/.git"
git -C "$repo" remote remove origin 2>/dev/null || true
git -C "$repo" reset --hard --quiet
echo "restored: $(git -C "$repo" log --oneline -1)"
echo "tree: $(git -C "$repo" status --porcelain | wc -l | tr -d ' ') modified files"
