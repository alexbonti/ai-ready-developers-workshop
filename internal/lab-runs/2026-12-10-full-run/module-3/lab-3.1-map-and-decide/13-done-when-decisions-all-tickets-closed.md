# Done when: decisions, all tickets closed

Step 116 of the run · shell command · exit 0

## Command

```bash
sed -n '/## Decisions so far/,/## Not yet/p' .scratch/csv-import/map.md; echo open tickets: $(grep -L -E '^(\*\*)?Status:(\*\*)? *(resolved|closed|done)' .scratch/csv-import/issues/*.md | wc -l); git status --short
```

## Output

```text
## Decisions so far

<!-- one line per resolved ticket: [title](issues/NN-slug.md): gist -->

- [What happens to the valid rows when an apply has invalid rows](issues/01-partial-apply-policy.md):
  all or nothing, with no caller flag; the plan is the valid rows only, in file order, with the
  values they'd be saved with.
- [What the idempotency key protects against and what a replay returns](issues/02-idempotency-key-semantics.md):
  the key is required on applies only and is global. Only a successful apply uses it up. The same
  key with a different `projectId` or `csv` is rejected. A replay returns the original response as
  it was, plus a replay marker. Keys never expire.
- [Response bodies and status codes for every import outcome](issues/03-response-shapes-and-status-codes.md):
  - **Statuses:**
    - dry run `200`;
    - apply `201`;
    - apply rejected for row errors `422`, through a new helper;
    - replay `200` with `replayed: true`;
    - key reused with a different body `409 conflict`;
    - every request-level problem `400 bad_request`.
  - **One body shape:** every outcome that isn't an error returns
    `{ dryRun, summary, plan, created, errors, replayed? }`.
  - **One entry per row problem:** `{ line, field, message }`, using the `POST /tasks` wording.
  - The ticket has an example body for each outcome.

## Not yet specified
open tickets: 0
 M GLOSSARY.md
```
