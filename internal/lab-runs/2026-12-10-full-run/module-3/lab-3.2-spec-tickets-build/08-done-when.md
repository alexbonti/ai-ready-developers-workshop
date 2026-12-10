# Done when

Step 126 of the run · shell command · exit 0

## Command

```bash
ls .scratch/*/spec.md; git log --oneline -4; head -10 .scratch/csv-import/issues/04-dry-run-on-a-clean-file.md; npm run check 2>&1 | grep -E 'Tests |All rules|error'
```

## Output

```text
.scratch/csv-import/spec.md
5c0bc62 add POST /imports dry run on a clean file
bcc86c6 chore: let agents commit on their own
2ec5c2e chore: add skills for Module 3
34972ea chore: deny git reset --hard, block finishing with a failing check
# 04: Dry run on a clean file

Status: done
Blocked by: None (can start immediately)
Spec: [CSV bulk import](../spec.md)

## What to build

The web client can send `POST /imports` with `dryRun: true` and a plain CSV file, with no quoted
cells, and get back the plan for the project without anything being written. A request that's
All rules passed.
[2m      Tests [22m [1m[32m46 passed[39m[22m[90m (46)[39m
```
