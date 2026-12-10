# Step 4: prove it yourself on the integration branch

Step 131 of the run · shell command · exit 0

## Command

```bash
git branch; IB=$(git for-each-ref --sort=-committerdate --format='%(refname:short)' refs/heads | grep -vxE 'main|main|slice|split-dump' | head -1); echo integration branch: $IB; git log --oneline --graph -15 $IB; git stash -u -q 2>/dev/null; git checkout -q $IB && npm run check 2>&1 | grep -E 'Tests |All rules|error'; git checkout -q main; git stash pop -q 2>/dev/null; for f in .scratch/csv-import/issues/../issues/*.md; do echo "$f: $(grep -m1 -iE 'status' $f)"; done; git ls-remote --heads origin | wc -l
```

## Output

```text
+ csv-import
* main
  slice
  split-dump
integration branch: csv-import
* 5c0bc62 add POST /imports dry run on a clean file
* bcc86c6 chore: let agents commit on their own
* 2ec5c2e chore: add skills for Module 3
* 34972ea chore: deny git reset --hard, block finishing with a failing check
* 2985e41 chore: probe the repo at session start
* 5a18f5d chore: add skills for Module 2
* ce8dc22 docs: add workbooks
* 82f50ed chore: initial commit
fatal: 'csv-import' is already used by worktree at '<taskflow>-integration'
.scratch/csv-import/issues/../issues/01-partial-apply-policy.md: Status: resolved
.scratch/csv-import/issues/../issues/02-idempotency-key-semantics.md: Status: resolved
.scratch/csv-import/issues/../issues/03-response-shapes-and-status-codes.md: # Response bodies and status codes for every import outcome
.scratch/csv-import/issues/../issues/04-dry-run-on-a-clean-file.md: Status: done
.scratch/csv-import/issues/../issues/05-row-errors-in-the-report.md: Status: ready-for-agent
.scratch/csv-import/issues/../issues/06-quoted-values-and-crlf-files.md: Status: ready-for-agent
.scratch/csv-import/issues/../issues/07-apply-create-the-plan-or-reject-the-file.md: Status: ready-for-agent
.scratch/csv-import/issues/../issues/08-idempotency-keys-and-replays.md: Status: ready-for-agent
2
```
