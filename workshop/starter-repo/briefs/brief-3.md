# CSV bulk import

We are moving three teams onto taskflow next month, and each of them has a
spreadsheet full of open work. Creating tasks one by one is not realistic.

Please add a bulk import endpoint. The CSV has a header row with the columns
`title`, `priority` and `dueDate`; `priority` and `dueDate` may be empty.
Clients send the file content in the JSON body of `POST /imports`, together with
the project the tasks belong to:

```json
{ "projectId": "prj_123", "csv": "title,priority,dueDate\n...", "dryRun": true, "idempotencyKey": "import-2026-06-15" }
```

What the endpoint needs to do:

- **Parse and validate.** Report every bad row in one response, with the line
  number, instead of stopping at the first problem. A bad row must not stop
  good rows from being reported.
- **Dry run.** With `dryRun: true` parse and validate, return the plan and the
  error report, and write nothing.
- **Apply.** Without `dryRun`, create the tasks from the plan in one go and
  return what was created.
- **Idempotency.** The `idempotencyKey` makes retries safe: sending the same
  key twice must not create duplicate tasks. The second response should say
  the request was replayed.
- **Error report.** The response should make it obvious which rows failed and
  why, and should keep the usual JSON error shape for request-level errors.
- **Tests.** Cover a clean file, a file with invalid rows, the dry run and the
  replay case.

Keep it inside the existing API style: no new dependencies, validation in
`src/domain/`, HTTP concerns in `src/routes/`, and make sure `npm test`,
`npm run typecheck` and `npm run check:rules` all pass.
