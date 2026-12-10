# 03: Apply all or nothing, with Replays

**What to build:** an apply (no `dryRun`, or `dryRun: false`) of a file with no Row errors creates every Task in the plan in one step and returns `201` with the full Task records in `created`. An apply with any Row error creates nothing and returns `422` with the full row report. With an `idempotencyKey`, a successful apply records the key; resending the same key, Project and CSV returns the stored response with `replayed: true`, and the same key with a different `projectId` or `csv` returns `409 conflict`. A rejected apply never records its key.

**Blocked by:** 01 (Dry run of a CSV import), 02 (The store remembers Idempotency keys)

**Status:** ready-for-agent

- [ ] Applying a clean file returns `201`; `created` matches `plan`, and the Tasks appear in `GET /tasks?projectId=…` in plan order.
- [ ] Applying a file with any Row error returns `422` with `errors` and `plan` filled and `created: []`, and creates no Task.
- [ ] An apply without a key works, with no Replay protection.
- [ ] Resending a successful apply with the same key, Project and CSV returns `201` with the original body and `replayed: true`, and creates no extra Task.
- [ ] The same key with a different `csv`, and with a different `projectId`, returns `409 conflict` and creates nothing.
- [ ] A `422` apply with a key, then the fixed file under the same key, returns `201`, not `409`.
- [ ] A dry run with a key neither looks it up nor records it.
- [ ] `fixtures/sample-requests.http` has an apply example.
- [ ] `npm run check` passes.
