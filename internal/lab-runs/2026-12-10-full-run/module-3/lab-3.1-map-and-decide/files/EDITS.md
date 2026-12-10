# Edits Claude made in this lab

In order. Each shows the text it replaced and the new text.

## `.scratch/csv-import/issues/01-partial-apply-policy.md` (step 106)

Before:

````text
Status: open
````

After:

````text
Status: claimed
````

## `GLOSSARY.md` (step 107)

Before:

````text
"archived", check which sense is meant.

````

After:

````text
"archived", check which sense is meant.

## Import

Creating many tasks in one project from a CSV file in a single request. An
import is either a dry run or an apply.

## Dry run

An import that only checks the file and reports its plan and row errors. It
creates nothing.
_Avoid_: preview, validate-only

## Apply

An import that creates tasks. It is all or nothing: if any row has an error,
no task is created.
_Avoid_: commit, execute

## Plan

The tasks an import would create: one entry per valid row, in file order, with
its line number and the values the task would be saved with. Invalid rows are
never part of the plan.

## Row error

A problem with one data row of an import file, identified by its line number
(the header is line 1). A row with errors is left out of the plan.
_Avoid_: validation failure, bad line

````

## `.scratch/csv-import/issues/01-partial-apply-policy.md` (step 108)

Before:

````text
The answer should be one rule, plus the plan's definition, that the idempotency ticket and the
response-shape ticket can build on.

````

After:

````text
The answer should be one rule, plus the plan's definition, that the idempotency ticket and the
response-shape ticket can build on.

## Answer

Decided with the user on 2026-12-10 (grilling).

**The rule: an apply is all or nothing.** If any data row has a row error, the apply creates no
tasks and returns the row report. If every row is valid, it creates exactly the plan. There is no
caller's-choice flag.

Why:
- **Retries stay safe.** Duplicate titles are allowed, so under partial apply, re-sending a fixed
  file would silently duplicate every row that already went in.
- **It matches the brief.** "Create the tasks from the plan in one go" means one whole write.
- **The dry run already covers "check first".** The web client dry-runs, shows the errors, and
  applies once the file is clean.
- **Idempotency gets simpler.** A rejected apply creates nothing, so there's no half-done result
  to store against a key.

**A file where every row is invalid** is not a special case. It behaves exactly like a file with
some invalid rows: no tasks are created and the row report is returned. This is different from
the brief's settled "file with no data rows" `400`, which is for a header-only file, or a header
plus blank lines, since blank lines are skipped. A file that has data rows, all of them invalid,
gets row errors, not a request-level error.

**"In one go" needs no extra guarantee.** The handler is synchronous, and `buildTask` and
`saveTask` can't fail partway through. The only rule is order: parse and validate every row and
build the whole plan before the first `saveTask`. Then call `saveTask` once per planned task in
the same synchronous handler, with no `await` between validating and writing. No new store method
and no rollback.

**Plan:** the tasks the import would create. It has one entry per valid row, in file order,
carrying the row's line number and the values the task would be saved with: title trimmed, empty
priority turned into `normal`, empty due date turned into `null`. Invalid rows are never in the
plan; they appear only as **row errors**, reported separately. A dry run returns the plan and the
row errors and writes nothing. On a file where every row is invalid, the plan is empty.

Terms settled into `GLOSSARY.md`: Import, Dry run, Apply, Plan, Row error.

Left to the other tickets: what a rejected apply stores against its key belongs to
[What the idempotency key protects against and what a replay returns](02-idempotency-key-semantics.md).
The status code and body for a rejected apply, and the shape of one row error entry, belong to
[Response bodies and status codes for every import outcome](03-response-shapes-and-status-codes.md).

````

## `.scratch/csv-import/issues/01-partial-apply-policy.md` (step 108)

Before:

````text
Status: claimed
````

After:

````text
Status: resolved
````

## `.scratch/csv-import/map.md` (step 108)

Before:

````text
<!-- one line per resolved ticket: [title](issues/NN-slug.md): gist -->

````

After:

````text
<!-- one line per resolved ticket: [title](issues/NN-slug.md): gist -->

- [What happens to the valid rows when an apply has invalid rows](issues/01-partial-apply-policy.md):
  all or nothing, with no caller flag; the plan is the valid rows only, in file order, with the
  values they'd be saved with.

````

## `.scratch/csv-import/issues/02-idempotency-key-semantics.md` (step 109)

Before:

````text
Status: open
````

After:

````text
Status: claimed
````

## `GLOSSARY.md` (step 110)

Before:

````text
## Row error
````

After:

````text
## Idempotency key

A name the client gives an apply so that sending the apply again cannot create
its tasks twice. A key stands for one apply across all projects. Only an apply
that created tasks uses up its key; dry runs and rejected applies leave it
free. A used key stays used until the store is reset.

## Row error
````

## `GLOSSARY.md` (step 111)

Before:

````text
free. A used key stays used until the store is reset.

````

After:

````text
free. A used key stays used until the store is reset.

## Replay

An apply sent again with a used idempotency key and the same project and file.
It creates nothing and returns the original result as it was, marked as a
replay. The same key with a different project or file is not a replay; it is
rejected.
_Avoid_: retry (a retry is what the client does; a replay is what the server
answers)

````

## `.scratch/csv-import/issues/02-idempotency-key-semantics.md` (step 112)

Before:

````text
- **Lifetime:** keys never expire and are only cleared by `reset()` or a restart. Confirm this,
  or set a limit.

````

After:

````text
- **Lifetime:** keys never expire and are only cleared by `reset()` or a restart. Confirm this,
  or set a limit.

## Answer

Decided with the user on 2026-12-10 (grilling).

Facts from the code that the answer relies on:
- **Requests can't overlap.** The handler is synchronous, so two requests with the same key run
  one after the other, and the second always sees what the first stored.
- **Rejections repeat.** Row errors depend only on the `csv` string, and request-level checks only
  on the request, so a rejected request sent again gets the same rejection.
- **The project is still there.** Projects can't be deleted. Only `reset()` removes them, and it
  clears the keys too, so a recorded key's project still exists.

**Required or optional.** The key is required on an apply: an apply without one is a request-level
`400`. On a dry run it is optional and ignored. A dry run never reads or writes the key store and
always checks the file fresh, even if its key was already used by an apply.

**Scope.** Global. One key stands for one apply across all projects. The same key with a different
`projectId` counts as a reused key (see "Same key, different body").

**What gets recorded.** Only a successful apply, meaning one that created tasks. A rejected apply
(row errors), a request-level `400` and a dry run record nothing. Why: under
[What happens to the valid rows when an apply has invalid rows](01-partial-apply-policy.md), a
rejected apply creates nothing, so recording it adds no safety. It would also lock out the user
who fixes the file and applies again with the same key. If dry runs recorded the key, the normal
flow would break: the client dry-runs, then applies the same body with `dryRun` changed.

**Same key, different body.** Rejected as a request-level error. Nothing is created and the key
store doesn't change. "The same body" means the same `projectId` and a `csv` string that matches
character for character, with no normalising first. `dryRun` is never compared, because only
applies reach the key check.

**When the key is checked.** On an apply:
1. Body-shape `400`s: not JSON, or a missing or malformed `projectId`, `csv` or `idempotencyKey`.
2. The key lookup. A matching key returns the replay. A non-matching key is rejected.
3. Everything else: unknown project, header, no data rows, row errors, then creating the tasks.

A replay doesn't parse the file again. A reused key with a bad file is reported as a key problem,
not as row errors.

**Replay content.** A snapshot: the original response body is stored and returned unchanged, plus
a marker that it's a replay. The tasks are shown as they were created, even if they've been edited
or deleted since.

**Lifetime.** Confirmed: keys never expire and have no cap. Only `reset()` or a restart clears
them.

Terms settled into `GLOSSARY.md`: Idempotency key, Replay. No ADR: the decision is easy to reverse,
and the brief rules out a new ADR.

Left to [Response bodies and status codes for every import outcome](03-response-shapes-and-status-codes.md):
- the status and error `code` for a key used with a different body (`409`/`conflict` from the
  existing helper is the obvious choice);
- the replay marker's field name, and the status a replay returns;
- the message for a missing key.

````

## `.scratch/csv-import/issues/02-idempotency-key-semantics.md` (step 112)

Before:

````text
Status: claimed
````

After:

````text
Status: resolved
````

## `.scratch/csv-import/map.md` (step 112)

Before:

````text
  values they'd be saved with.

````

After:

````text
  values they'd be saved with.
- [What the idempotency key protects against and what a replay returns](issues/02-idempotency-key-semantics.md):
  the key is required on applies only and is global. Only a successful apply uses it up. The same
  key with a different `projectId` or `csv` is rejected. A replay returns the original response as
  it was, plus a replay marker. Keys never expire.

````

## `.scratch/csv-import/issues/03-response-shapes-and-status-codes.md` (step 113)

Before:

````text
Status: open
````

After:

````text
Status: claimed
````

## `.scratch/csv-import/issues/03-response-shapes-and-status-codes.md` (step 115)

Before:

````text
Status: claimed
````

After:

````text
Status: resolved
````

## `.scratch/csv-import/issues/03-response-shapes-and-status-codes.md` (step 115)

Before:

````text
`POST /tasks/archive-sweep` (`src/routes/archive.ts`)
````

After:

````text
`POST /archive/run` (`src/routes/archive.ts`)
````

## `.scratch/csv-import/map.md` (step 115)

Before:

````text
  key with a different `projectId` or `csv` is rejected. A replay returns the original response as
  it was, plus a replay marker. Keys never expire.
````

After:

````text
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
````

## `.scratch/csv-import/map.md` (step 115)

Before:

````text
Nothing for now. The brief settles everything except the three tickets. Add an item here only if
a resolution turns up an in-scope question that can't be phrased sharply yet.
````

After:

````text
Nothing. All three tickets are resolved and none raised a new in-scope question. The way is clear.
The next step is `/to-spec`.
````

## `GLOSSARY.md` (step 115)

Before:

````text
An import that creates tasks. It is all or nothing: if any row has an error,
no task is created.
_Avoid_: commit, execute
````

After:

````text
An import that creates tasks. It is all or nothing: if any row has an error,
no task is created.
_Avoid_: commit, execute

## Rejected apply

An apply whose file has at least one row error. It creates nothing, reports
its plan and row errors, and leaves its idempotency key free. It is different
from a request that is malformed as a whole, which gets no row report.
_Avoid_: failed import, partial import
````

## `GLOSSARY.md` (step 115)

Before:

````text
(the header is line 1). A row with errors is left out of the plan.
````

After:

````text
(the header is line 1) and, when the problem is in one column, by that column.
One row can have several row errors, one per problem. A row with errors is
left out of the plan.
````
