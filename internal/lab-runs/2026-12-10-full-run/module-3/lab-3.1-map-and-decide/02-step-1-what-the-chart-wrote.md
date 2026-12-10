# Step 1: what the chart wrote

Step 105 of the run · shell command · exit 0

## Command

```bash
find .scratch -type f | sort; for f in .scratch/csv-import/issues/*.md; do echo "== $f"; grep -m3 -E '^(\*\*)?(Type|Status|Blocked)' "$f"; done
```

## Output

```text
.scratch/csv-import/issues/01-partial-apply-policy.md
.scratch/csv-import/issues/02-idempotency-key-semantics.md
.scratch/csv-import/issues/03-response-shapes-and-status-codes.md
.scratch/csv-import/map.md
== .scratch/csv-import/issues/01-partial-apply-policy.md
Type: grilling
Status: open
Blocked by: none
== .scratch/csv-import/issues/02-idempotency-key-semantics.md
Type: grilling
Status: open
Blocked by: 01
== .scratch/csv-import/issues/03-response-shapes-and-status-codes.md
Type: grilling
Status: open
Blocked by: 01, 02
```
