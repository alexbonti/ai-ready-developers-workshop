# Step 2: grill

Step 041 of the run · Claude prompt · exit 0

## Prompt

```text
/grill-me briefs/brief-2.md
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"c793a66f-60e9-47d9-a1ee-ba9f73249ad7","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid"
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"c793a66f-60e9-47d9-a1ee-ba9f73249ad7","hook_name":"SessionStart:startup","hook_event":"SessionStart","outp
[SKILL LOADED] grilling
[tool] Read {"file_path":"<scratch>
[tool] Bash cd "<taskflow>" && git ls-files | grep -v '
[tool] Bash cd "<taskflow>" && cat GLOSSARY.md docs/adr
[tool] Bash cd "<home>/Documents/GitHub/founder-handbook" 2>/dev/null && grep -n -i -E "api|filter|tenan|user" reference/c
[tool] Bash cd "<home>/Documents/GitHub/founder-handbook" && grep -n -i -E "^#|filter|query|id|version" 03-foundations/pub
[HOOK] 1:# Public API 5:**Rule: one dated version, evolve by adding, detect breaking changes by machine, and document from the real spec.** `[proven]` 7:## Contract 11
I've read the brief and the code. Before the questions, here is what the code shows, because it settles some of the brief's questions on its own:

- **There are no users or logins.** Nothing identifies who sent a request, so filters can't be personal unless we build user identity first.
- **`GET /tasks` only filters by `projectId` and exact `status`.** It has no priority filter, no "not done", no archived flag, no relative dates, and no lookup by project name. So none of your three example filters works today, not even "everything in Support", which would need the project's id.
- **"Tasks I meant to finish" doesn't match any field.** Tasks have no assignee, and the only timestamp is `updatedAt`. There is no "completed at" or "due last week" query.
- **Projects can't be deleted.** There is no delete route, so the deleted-project question has nothing to act on yet.
- **Records are kept in memory** (ADR 0001). A saved filter is data people write, not something we can work out from the task list, so it needs its own storage.

Round 1 is below. Each question can be answered now, without waiting on the others.

---

❓ **Q1** - **Shared across the workspace**: Saved filters are shared. Anyone can see, use, and reuse any filter. Making them personal waits until we have user identity, which is a separate brief.

➡️ Yes, shared. Personal filters can't work without users, and shared is what you leaned towards anyway.

---

❓ **Q2** - **A saved filter is just a saved `GET /tasks` query**: A filter stores exactly the parameters `GET /tasks` accepts, and nothing else. If you want a filter to support a new condition (priority, "not done", archived, date ranges, project by name), we add it to `GET /tasks` first. Saved filters then get it for free. So example 1 works once you use the project id, and examples 2 and 3 wait until `GET /tasks` can express them.

➡️ Yes. This keeps one filtering engine and avoids a second query language. Examples 2 and 3 become their own tickets against `GET /tasks`.

---

❓ **Q3** - **Own storage, in a third in-memory Map**: Saved filters get their own `Map` in `src/store/memory.ts`, with store methods next to the existing ones. They're lost on restart, the same as projects and tasks, per ADR 0001.

➡️ Yes.

---

❓ **Q4** - **Both an id and a unique name, like projects**: Each filter gets an id like `flt_…`, which never changes, and a name. Names must be unique: a duplicate gets `409 conflict`, the same as `POST /projects`. Names are trimmed and limited to 120 characters.

➡️ Yes. Use the id in URLs and links, and show the name to people. Rejecting duplicate names avoids two "Support" filters that look the same.

---

❓ **Q5** - **Apply a filter with its own endpoint, not a new `GET /tasks` parameter**: A client runs a filter with `GET /saved-filters/:id/tasks`. Adding `?filter=<id>` to `GET /tasks` would mean deciding what happens when a saved filter and explicit parameters conflict, and it would change the most-used endpoint.

➡️ Yes, a separate endpoint. A `?filter=` parameter can come later if clients want to narrow a saved filter further.

---

❓ **Q6** - **No separate sharing feature**: Every filter is already shared (Q1), so "sending a teammate a link" just means sending `/saved-filters/:id/tasks`. We don't need invites, permissions, or share tokens.

➡️ Yes.

---

❓ **Q7** - **Missing projects: check when saving, return an empty list when running**: Saving a filter whose `projectId` doesn't exist returns `400`, the same as `POST /tasks`. If a project somehow goes missing later, running the filter returns `[]`, which is what `GET /tasks?projectId=<unknown>` returns today. We decide anything more when a project-delete route exists.

➡️ Yes. No delete route exists, so this is enough for now.

---

❓ **Q8** - **Record it in the glossary and an ADR**: Add a "Saved filter" entry to `GLOSSARY.md`. Add ADR 0003 covering the new public type and the extra store methods; AGENTS.md requires an ADR when a public type changes.

➡️ Yes.

---

Once these are settled, round 2 will choose the slice. My current proposal is `POST /saved-filters`, `GET /saved-filters` and `GET /saved-filters/:id/tasks`, supporting `projectId` and `status` only, with editing and deleting filters left out. Round 2 will also decide the response shapes and test cases.

The handbook's Public API page is the matching one. I'm following its "evolve by adding" rule: this design only adds endpoints and doesn't change `GET /tasks`.

--- turn: 57 s, 8 turns
--- skills loaded: grilling · subagent tool calls: 0 · hook messages: 3
```

Full transcript (stream-json): `transcripts/041.jsonl.gz`
