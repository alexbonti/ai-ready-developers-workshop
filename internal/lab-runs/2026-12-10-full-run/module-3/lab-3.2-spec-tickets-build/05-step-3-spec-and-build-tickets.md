# Step 3: spec and build tickets

Step 123 of the run · shell command · exit 0

## Command

```bash
find .scratch -type f | sort; for f in $(grep -rl -iE 'ready-for-agent' .scratch --include='*.md' | grep /issues/); do echo "== $f"; grep -m2 -iE 'blocked by|status' $f; done
```

## Output

```text
.scratch/csv-import/issues/01-partial-apply-policy.md
.scratch/csv-import/issues/02-idempotency-key-semantics.md
.scratch/csv-import/issues/03-response-shapes-and-status-codes.md
.scratch/csv-import/issues/04-dry-run-on-a-clean-file.md
.scratch/csv-import/issues/05-row-errors-in-the-report.md
.scratch/csv-import/issues/06-quoted-values-and-crlf-files.md
.scratch/csv-import/issues/07-apply-create-the-plan-or-reject-the-file.md
.scratch/csv-import/issues/08-idempotency-keys-and-replays.md
.scratch/csv-import/map.md
.scratch/csv-import/spec.md
== .scratch/csv-import/issues/04-dry-run-on-a-clean-file.md
Status: ready-for-agent
Blocked by: None (can start immediately)
== .scratch/csv-import/issues/05-row-errors-in-the-report.md
Status: ready-for-agent
Blocked by: 04
== .scratch/csv-import/issues/06-quoted-values-and-crlf-files.md
Status: ready-for-agent
Blocked by: 05
== .scratch/csv-import/issues/07-apply-create-the-plan-or-reject-the-file.md
Status: ready-for-agent
Blocked by: 05
== .scratch/csv-import/issues/08-idempotency-keys-and-replays.md
Status: ready-for-agent
Blocked by: 07
```
