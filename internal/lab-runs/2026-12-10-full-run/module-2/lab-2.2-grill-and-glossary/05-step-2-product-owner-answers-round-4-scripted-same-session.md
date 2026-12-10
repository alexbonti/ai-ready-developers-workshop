# Step 2: product owner answers, round 4 (scripted) (same session)

Step 044 of the run · Claude prompt · exit 0

## Prompt

```text
Yes to every recommended answer, except two: a saved filter is applied with GET /tasks?filter=<id>; and what wins when the request also sends status or projectId, leave it open, we'll prototype it. Next round.
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"fd7e07c6-6d32-4b0d-bcd8-854c4eabf983","hook_name":"SessionStart:resume","hook_event":"SessionStart","uuid":
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"fd7e07c6-6d32-4b0d-bcd8-854c4eabf983","hook_name":"SessionStart:resume","hook_event":"SessionStart","outpu
There isn't another round: every decision is made. Your two changes are already in the design. Filters are applied with `GET /tasks?filter=<id>`. Until the prototype picks a rule, sending `filter` with `status` or `projectId` returns `400`, which leaves every option open. Your last three replies were word for word the same, so I'm reading this one as yes to Q18–Q21.

Here is the whole design. Please confirm it's right before I build anything.

**Design**
- **Scope:** filters are shared across the workspace. There are no users yet, so filters can't be personal.
- **What a filter holds:** a saved filter is just a saved `GET /tasks` query. Its `criteria` can only hold `projectId` and `status`. Unknown keys and empty `criteria` are rejected. Both saving a filter and `GET /tasks` check criteria with the same shared parser.
- **Storage:** filters live in a third in-memory Map, per ADR 0001.
- **Identity:** each filter has a `flt_…` id and a name. Names must be unique (`409` on a duplicate), are compared case-sensitively, and are limited to 120 characters.
- **Applying a filter:** `GET /tasks?filter=<id>`.
  - An unknown or empty id returns `400`.
  - Sending `filter` with `status` or `projectId` returns `400` until the prototype decides.
- **Sharing:** there's no sharing feature. To share a filter, send the `?filter=<id>` URL.
- **Missing projects:** saving a filter with a `projectId` that doesn't exist returns `400`. Running a filter whose project has gone returns `[]`.

**Slice:** `POST /saved-filters`, `GET /saved-filters` and `GET /tasks?filter=<id>`. Editing, deleting and fetching a single filter are left out.

**Build plan:** four commits.
1. Glossary entry and ADR 0003
2. Move the criteria parser, with no change in behaviour
3. Create and list endpoints
4. `?filter=` on `GET /tasks`

Each commit is built test-first and covered by the test list in Q20.

**After the slice:**
- a prototype for which side wins when `filter` is sent with `status` or `projectId`
- new conditions on `GET /tasks`: priority, "not done", and dates, for your examples 2 and 3
- personal filters once users exist
- editing and deleting filters
- what happens to filters when a project is deleted

Two problems outside this brief are still open: `POST /tasks/:id/archive` is defined twice, and AGENTS.md says `npm run tests` where it means `npm test`.

Do we agree on the design? If yes, I'll create a branch off `slice` and start with commit 1.

--- turn: 11 s, 1 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2
```

Full transcript (stream-json): `transcripts/044.jsonl.gz`
