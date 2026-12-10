# Spec: CSV bulk import (`POST /imports`)

Status: ready-for-agent
Source: [brief](../../briefs/brief-3.md). Every open question in the brief is decided below.
Tickets: [issues/](issues/)

## Problem Statement

Three teams move onto taskflow next month. Each has a spreadsheet of open work, often hundreds of rows. The only way to get work in today is `POST /tasks`, one Task at a time. That is too slow, and if it fails partway through, the Project is left half filled. Nobody can easily tell which rows made it in or why a row was refused. If a client retries after a network failure, it can create every Task twice.

## Solution

A new endpoint, `POST /imports`, takes a Project id and the text of a CSV export in the JSON body. It checks every data row against the same rules as `POST /tasks` and reports every problem in one response, by line and column.

- **Dry run** (`dryRun: true`): the client sees the Import plan and every Row error, and nothing is written.
- **Apply:** the endpoint creates every Task in the Import plan in one atomic step, or none of them if the file has any Row error. The client fixes the file and sends it again, whole.
- **Idempotency key:** with an optional key, a retried apply that already succeeded gets a Replay (the original response, marked `replayed: true`) and no duplicate Tasks.

Every case that has a row report uses one response envelope. Request-level errors use the usual `{ "error": { "code", "message" } }` shape.

## User Stories

1. As a team lead moving to taskflow, I want to import a whole spreadsheet export into a Project in one request, so that I don't create hundreds of Tasks by hand.
2. As a team lead, I want to send the CSV text in the JSON body together with the `projectId`, so that the web client can upload a file without a multipart upload.
3. As a team lead, I want to preview an import with `dryRun: true`, so that I can see what would be created before anything is written.
4. As a team lead, I want a dry run to write nothing, so that previewing a bad file has no side effects.
5. As a team lead, I want a dry run to show every Row error in the file at once, so that I can fix them all in one pass instead of one per round trip.
6. As a team lead, I want each Row error to carry the line number, with the header counted as line 1, so that I can find the row in my spreadsheet.
7. As a team lead, I want each Row error to name the column at fault, so that the client can highlight the exact cell.
8. As a team lead, I want a row with two bad cells to produce two Row errors, so that I see both problems before I resend.
9. As a team lead, I want Row error messages to read the same as `POST /tasks` errors, so that the same mistake has the same explanation everywhere.
10. As a team lead, I want a row with the wrong number of cells reported as one Row error, with no column, saying how many cells it had, so that I can spot a broken quote or a missing comma.
11. As a team lead, I want Row errors sorted by line and then by column (`title`, `priority`, `dueDate`), so that the report reads top to bottom like my file.
12. As a team lead, I want the dry run to return the Import plan (one entry per valid row, with its line number), so that I can check what each valid row will become.
13. As a team lead, I want plan entries to show normalized values (trimmed title, empty priority as `normal`, empty due date as `null`), so that the preview matches the Tasks that will be created.
14. As a team lead, I want the plan to be filled even when some rows have errors, so that I can review the good rows while I fix the bad ones.
15. As a team lead, I want an apply to create every Task in the Import plan when the file has no Row errors, so that the whole spreadsheet lands in one go.
16. As a team lead, I want an apply on a file with any Row error to create nothing, so that I never end up with a half-imported Project.
17. As a team lead, I want a rejected apply to return the full row report, the same as a dry run, so that I can fix the file without running a separate dry run first.
18. As a team lead, I want to resend the fixed file whole, so that I don't have to cut it down to the failed rows, which would risk duplicates.
19. As a team lead, I want a successful apply to return the full created Task records, in plan order, so that the client can show or link to them right away.
20. As a web client developer, I want a dry run to return `200`, so that a preview with or without errors is a normal successful read.
21. As a web client developer, I want a successful apply to return `201`, like `POST /tasks`, so that "created" means the same across the API.
22. As a web client developer, I want an apply rejected for Row errors to return `422`, so that the status alone tells it apart from a request-level `400`.
23. As a web client developer, I want every row-report response to have the same five keys (`dryRun`, `replayed`, `plan`, `errors`, `created`), so that I handle one type.
24. As a web client developer, I want no count fields, so that there's one source of truth and I take array lengths.
25. As a web client developer, I want an optional `idempotencyKey` on an apply, so that I can retry safely after a timeout.
26. As a web client developer, I want a retried successful apply with the same key, Project and CSV to return the original response with `replayed: true` and status `201`, so that my retry logic can treat it as success without creating duplicates.
27. As a web client developer, I want a Replay to return the stored response rather than the current Tasks, so that the answer is the same every time, even after Tasks were edited, archived or deleted.
28. As a web client developer, I want a known key sent with a different `projectId` or `csv` to get `409 conflict`, so that a reused key can't silently return or create the wrong import.
29. As a web client developer, I want a key to be recorded only by an apply that created Tasks, so that after a rejected apply I can fix the file and resend under the same key.
30. As a web client developer, I want dry runs to ignore the key (no lookup, nothing stored), so that previews never use up or clash with a key.
31. As a web client developer, I want keys to be global, not per Project, so that one key always means one import.
32. As a web client developer, I want an apply without a key to work like `POST /tasks` with no replay protection, so that the key stays optional.
33. As a web client developer, I want request-level problems (body not JSON, body not an object, missing or unknown `projectId`, missing `csv`, wrong-typed `dryRun` or `idempotencyKey`, wrong header, no data rows) to return `400 bad_request` with a clear message and no row report, so that I can tell a malformed request from a bad file.
34. As a team lead, I want the header columns accepted in any order, so that rearranging spreadsheet columns doesn't break the import.
35. As a team lead, I want quoted values with commas and `""` escapes read correctly, so that titles such as `Fix "login", again` import intact.
36. As a team lead, I want blank lines skipped but still counted in line numbers, so that reported lines match my editor.
37. As a team lead, I want duplicate titles allowed, so that real-world spreadsheets with repeated items import as they are.
38. As a developer on taskflow, I want CSV reading and row validation in the domain layer, reusing the task validation, so that the import and `POST /tasks` can't drift apart.
39. As a developer on taskflow, I want idempotency keys cleared by `store.reset()`, so that tests stay isolated.
40. As a developer on taskflow, I want an example request in `fixtures/sample-requests.http`, so that I can try the endpoint by hand.

## Implementation Decisions

**Modules**

- **Import domain module** (new, in the domain layer). It is pure and has no HTTP or store access. It takes the raw CSV string and returns either a request-level failure (wrong header, no data rows) or an Import plan plus a list of Row errors. It does CSV reading in the settled dialect: comma separator, double quotes only around values containing a comma, `""` as a literal quote, no line breaks inside cells. It also checks the header, numbers the lines and validates each row. It reuses `validateTaskTitle`, `isTaskPriority` and `isIsoDate`, so Row error messages come from the same rules as `POST /tasks`.
- **Imports route module** (new, in the routes layer). It is a thin handler for `POST /imports`: validate the request, consult the store for the Project and the Idempotency key, call the import domain module, build the response. It is added to the route table in the composition root.
- **Memory store** (modified). It gets one more map, from Idempotency key to its recorded import: the `projectId`, the `csv` string, and the stored response (status and body). It gains a lookup and a record method, and `reset()` clears this map too. This follows ADR 0001 and needs no new ADR.

**Request contract**

`{ "projectId": string, "csv": string, "dryRun"?: boolean, "idempotencyKey"?: string }`. If `dryRun` is absent or `false`, the request is an apply. There is no snake_case `project_id` alias: that hack in `POST /tasks` exists for an old mobile build, and only the web client calls this endpoint.

**Processing order** (the first failure wins, as in `POST /tasks`):

1. Body is valid JSON and an object. The router already sends `request body must be valid JSON` and rejects non-object JSON. The handler also rejects a missing body with `request body must be a JSON object`.
2. `projectId` is a string, or `projectId is required`. The Project exists, or `unknown project: <id>`.
3. `csv` is a string, or `csv is required`.
4. `dryRun`, if present, is a boolean, or `dryRun must be a boolean`. `idempotencyKey`, if present, is a string, or `idempotencyKey must be a string`.
5. The header is exactly the three names `title`, `priority`, `dueDate`, each once, in any order, or `csv header must be exactly title, priority, dueDate`. At least one non-blank data line, or `csv has no data rows`.
6. **Apply with a key only:** if the key is recorded, an identical `projectId` and `csv` (exact string equality) return the Replay. Anything else returns `409` via `conflict()` with `idempotency key "<key>" was already used for a different import`. This lookup comes before row validation, so a known key with a different file is a `409`, never a `422`.
7. Build the Import plan and the Row errors.
8. Dry run: `200`. Apply with any Row error: `422`, nothing written, key not recorded. Apply with none: save every Task in the plan in one synchronous loop (nothing can interleave in the single-process store), record the key with the response if one was sent, and return `201`.

All request-level errors are `400` with code `bad_request` from `badRequest()`. There are no new error codes.

**Rows**

- Line numbers are physical lines, and the header is line 1. Blank lines are skipped but still counted.
- Cells are mapped to columns by the header's order. An empty `priority` means `normal`. An empty `dueDate` means `null`.
- Row error messages are exactly the ones from `POST /tasks`: `title is required`, `title must be at most 120 characters`, `priority must be one of low, normal, high`, `dueDate must be a YYYY-MM-DD date`. There is one Row error per bad cell.
- A row whose cell count isn't 3 gives a single Row error with `field: null` and `row must have 3 cells, found <n>`. Its cells aren't checked and it never enters the plan.
- Row errors are sorted by `line`, then by the fixed column order `title`, `priority`, `dueDate`, whatever the header order.

**Response shapes**

```json
// Row error
{ "line": 4, "field": "priority", "message": "priority must be one of low, normal, high" }
// Plan entry: values as the created Task will have them
{ "line": 2, "title": "Write spec", "priority": "normal", "dueDate": null }
// Envelope: all five keys in every row-report case
{ "dryRun": false, "replayed": false, "plan": [], "errors": [], "created": [] }
```

| Case | Status | Body |
| --- | --- | --- |
| Dry run, no Row errors | `200` | envelope, `dryRun: true`, `errors: []`, `created: []` |
| Dry run with Row errors | `200` | envelope, `dryRun: true`, `errors` filled, `created: []` |
| Apply, no Row errors | `201` | envelope, `dryRun: false`, `errors: []`, `created` = full Task records in plan order |
| Apply with Row errors | `422` | envelope, `dryRun: false`, `errors` filled, `plan` filled, `created: []` |
| Replay | `201` | stored original body with `replayed: true` |
| Known key, different `projectId` or `csv` | `409` | `{ "error": { "code": "conflict", "message": … } }` |
| Request-level error | `400` | `{ "error": { "code": "bad_request", "message": … } }` |

`plan` is filled whenever the request got as far as row validation. `created` is `[]` unless an apply succeeded. `replayed` is `false` everywhere except on a Replay.

**Idempotency key semantics**

The key is optional and global. It is ignored on dry runs, and only an apply that created Tasks records it. A Replay is the stored response, not rebuilt from current Tasks. Keys never expire: they live until `reset()` or a restart.

## Testing Decisions

- **Main seam: the HTTP API.** `tests/imports.test.ts` starts the real app with `createApp()` on a random port and calls it with `fetch`. It resets the store and creates a Project in `beforeEach`, exactly like `tests/tasks.test.ts` (the prior art). Everything the endpoint does is visible through responses and through `GET /tasks?projectId=…`.
- **Second seam: the store's key map.** `tests/store.test.ts` (new) calls the store's lookup and record methods directly, and checks that `reset()` clears recorded keys. This is the only test that reaches past the HTTP API, so the store can be built before the endpoint uses it.
- **A good test checks only external behaviour:** status codes, response bodies and which Tasks exist afterwards, never internal functions or data structures. Tests must fail without the change.
- **Cases to cover** (the brief's list, made concrete by the decisions):
  - Clean file, applied: `201`, `created` matches `plan`, the Tasks appear in `GET /tasks`.
  - File with invalid rows, applied: `422`, every Row error with line and field, `plan` holds the valid rows, no Tasks created.
  - Row-level details: two bad cells in one row give two Row errors; a wrong cell count gives `field: null`; sort order; a header in a different column order; quoted commas and `""`; blank lines counted in line numbers; an empty priority becomes `normal`.
  - Dry run, clean and with errors: `200`, nothing written, `created: []`.
  - Replay: apply with a key, then resend: `201`, `replayed: true`, same body otherwise, no extra Tasks.
  - Conflict: same key with a different `csv`, and with a different `projectId`: `409`, nothing created.
  - Key not recorded on rejection: a `422` apply with a key, then the fixed file under the same key gives `201`, not `409`.
  - Each request-level `400`: invalid JSON, non-object body, missing `projectId`, unknown Project, missing `csv`, wrong-typed `dryRun`, wrong-typed `idempotencyKey`, wrong header, no data rows. Each asserts code `bad_request` and that there is no row report.
- `npm run check` (typecheck, rules and tests) must pass.

## Out of Scope

- Partial apply and any client-chosen apply mode.
- Expiry or limits on Idempotency keys, per-Project key scopes, and the IETF `Idempotency-Key` header or any outside standard.
- Other CSV dialects (other separators, line breaks inside cells, other encodings) and files much larger than about 400 rows.
- New ADRs, new dependencies, new error codes, and documentation changes other than the example in `fixtures/sample-requests.http`.
- Persisting imports or keys beyond the in-memory store.

## Further Notes

- Terms: **Import plan** is the list of valid rows, normalized. A **Row error** is one problem in one row. An **Idempotency key** names one apply. A **Replay** is the stored response returned for a repeated key. Project and Task are in `GLOSSARY.md`.
- Nothing here contradicts an ADR. The new store map follows ADR 0001's process-local store, and `reset()` clears it.
- Replay safety relies on Projects never being deleted (there is no such route today), so an identical resend always passes the request-level checks again before the key lookup.
