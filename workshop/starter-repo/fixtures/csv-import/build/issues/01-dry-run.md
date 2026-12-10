# 01: Dry run of a CSV import

**What to build:** a web client sends `POST /imports` with a `projectId`, the CSV text and `dryRun: true`, and gets back `200` with the Import plan and every Row error, while nothing is written. Every request-level problem gets a `400 bad_request` with no row report. This is the endpoint's first slice: the new import domain module, the new route wired into the route table, and the example in `fixtures/sample-requests.http`. An apply (no `dryRun`) is ticket 03; until then it may return `400` with `apply is not supported yet`.

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] A dry run of a clean file returns `200` with the envelope `{ dryRun: true, replayed: false, plan, errors: [], created: [] }`, one plan entry per data row, with normalized values.
- [ ] A dry run of a file with invalid rows returns `200` with every Row error (`line`, `field`, `message`), sorted by line then column, and `plan` holds only the valid rows.
- [ ] Two bad cells in one row give two Row errors; a row with the wrong cell count gives one Row error with `field: null`.
- [ ] The header is accepted in any column order; quoted commas and `""` are read correctly; blank lines are skipped but counted.
- [ ] Each request-level problem in the spec's processing order (steps 1 to 5) returns `400 bad_request` with its message and no row report.
- [ ] No Task exists after any dry run.
- [ ] `fixtures/sample-requests.http` has a dry-run example.
- [ ] `npm run check` passes.
