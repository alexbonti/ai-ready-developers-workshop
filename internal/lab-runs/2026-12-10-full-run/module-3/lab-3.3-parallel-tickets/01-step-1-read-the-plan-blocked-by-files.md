# Step 1: read the plan (Blocked by, files)

Step 129 of the run · shell command · exit 0

## Command

```bash
for f in .scratch/csv-import/issues/../issues/*.md; do echo "== $f"; grep -m2 -iE 'status|blocked by' $f; done
```

## Output

```text
== .scratch/csv-import/issues/../issues/01-partial-apply-policy.md
Status: resolved
Blocked by: none
== .scratch/csv-import/issues/../issues/02-idempotency-key-semantics.md
Status: resolved
Blocked by: 01
== .scratch/csv-import/issues/../issues/03-response-shapes-and-status-codes.md
# Response bodies and status codes for every import outcome
Status: resolved
== .scratch/csv-import/issues/../issues/04-dry-run-on-a-clean-file.md
Status: done
Blocked by: None (can start immediately)
== .scratch/csv-import/issues/../issues/05-row-errors-in-the-report.md
Status: ready-for-agent
Blocked by: 04
== .scratch/csv-import/issues/../issues/06-quoted-values-and-crlf-files.md
Status: ready-for-agent
Blocked by: 05
== .scratch/csv-import/issues/../issues/07-apply-create-the-plan-or-reject-the-file.md
Status: ready-for-agent
Blocked by: 05
== .scratch/csv-import/issues/../issues/08-idempotency-keys-and-replays.md
Status: ready-for-agent
Blocked by: 07
```
