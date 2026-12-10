# Step 3: cut the tickets (same session)

Step 121 of the run · Claude prompt · exit 0

## Prompt

```text
/to-tickets
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"141707cb-5f9a-4bbb-8eea-b16700540dd7","hook_name":"SessionStart:resume","hook_event":"SessionStart","uuid":
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"141707cb-5f9a-4bbb-8eea-b16700540dd7","hook_name":"SessionStart:resume","hook_event":"SessionStart","outpu
Before writing any files, here's the proposed breakdown for you to approve.

**A numbering clash.** This repo's tracker numbers work tickets from `01` in `.scratch/csv-import/issues/`, but `01` to `03` there are already the map's grilling tickets. I suggest numbering the work tickets **04 to 08** in the same folder, so nothing is renamed and the links from `map.md` keep working. The other option is a separate folder, but that would break the convention.

**No prefactor needed.** The shared title rule (`validateTaskTitle`), `isTaskPriority` and `isIsoDate` are already in the domain layer. The only new pieces are the `422` helper and the key map, each small enough to go in with the ticket that first needs it.

## Proposed tickets

**04: Dry run on a clean file**
- **Blocked by:** none (can start immediately)
- **Delivers:**
  - `POST /imports` is added to the app.
  - A dry run on a plain, unquoted file returns `200` with the import envelope: `dryRun`, `summary`, the plan with the values tasks would be saved with, an empty `created` and an empty `errors`. Nothing is written.
  - The header is accepted in any order.
  - Every dry-run request-level `400` works: missing body, `projectId`, `csv`, `dryRun` not a boolean, unknown project, wrong header (including an empty `csv`), and no data rows.
  - HTTP tests cover all of the above.

**05: Row errors in the report**
- **Blocked by:** 04
- **Delivers:**
  - A dry run on a file with bad rows returns every row error as `{ line, field, message }`, one entry per problem, sorted by line and then by column.
  - Messages use the `POST /tasks` wording.
  - A row with the wrong number of cells gets `field: null`.
  - Bad rows stay out of the plan, and the summary counts are right.
  - A file where every row is invalid gets a row report, not a `400`.
  - Blank lines are skipped without shifting line numbers.

**06: Quoted values and CRLF files**
- **Blocked by:** 05
- **Delivers:**
  - Quoted cells with commas and `""` import correctly.
  - An unclosed quote gives the whole-row error `row has an unclosed quote`.
  - CRLF exports read the same as LF exports.

**07: Apply: create the plan or reject the file**
- **Blocked by:** 05
- **Delivers:**
  - An apply on a clean file creates every task in file order and returns `201` with `created` and `replayed: false`.
  - An apply with any row error creates nothing and returns `422` with the same report. This adds the new `422` helper.
  - An apply without a valid `idempotencyKey` is a `400`. The key is still only checked for presence here; it isn't stored yet.
  - Adds the sample request to the sample requests file.

**08: Idempotency keys and replays**
- **Blocked by:** 07
- **Delivers:**
  - A key map in the store, cleared by `reset()`.
  - A successful apply records its key, and resending it returns the stored `201` body with `replayed: true` and status `200`, without creating anything new. The body stays the same even after the tasks have been edited.
  - The same key with a different `projectId` or `csv` returns `409 conflict`.
  - A rejected apply leaves the key free, so the fixed file can be applied again with the same key.
  - Dry runs ignore the key.

```
04 ─► 05 ─┬─► 06
          └─► 07 ─► 08
```

06 and 07 can run in parallel once 05 is done.

## Questions for you

1. **Granularity:** 04 is the biggest ticket, because it adds the route and all the dry-run `400`s. I could split the `400`s into their own ticket after 04. Do you want that, or does it fit as is?
2. **Blocking edges:** 07 depends on 05 only because a rejected apply needs row errors. I could split the clean-file apply so it depends only on 04, but that adds a ticket. Is the current edge fine?
3. **Merges:** 06 is small. It could fold into 05 if you'd rather have four tickets than five.
4. **Numbering:** is 04 to 08 in the existing `issues/` folder OK?

--- turn: 26 s, 1 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2
```

Full transcript (stream-json): `transcripts/121.jsonl.gz`
