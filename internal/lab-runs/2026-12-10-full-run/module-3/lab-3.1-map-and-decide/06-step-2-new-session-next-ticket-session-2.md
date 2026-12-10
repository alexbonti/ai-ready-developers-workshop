# Step 2: new session, next ticket (session 2)

Step 109 of the run · Claude prompt · exit 0

## Prompt

```text
/wayfinder .scratch/csv-import/map.md
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"703a50e3-8cdc-453a-82b8-f643de38ed82","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid"
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"703a50e3-8cdc-453a-82b8-f643de38ed82","hook_name":"SessionStart:startup","hook_event":"SessionStart","outp
[tool] Glob {"pattern":".scratch/csv-import/**/*"}
[tool] Grep {"pattern":"Wayfinding operations","-i":true}
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
Ticket 01 is resolved, so the frontier is **What the idempotency key protects against and what a replay returns**. Claiming it before any work.
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[SKILL LOADED] grilling
[SKILL LOADED] domain-modeling
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Grep {"pattern":"conflict\\(|idempot|replay","path":"<home>\\AppData\\Local\\Temp\\claude\\s\
I've read the brief, the glossary (ticket 01 added its terms there), the store, `POST /tasks`, `respond.ts` and ADR 0001. Some facts from the code that the questions below rely on:

- **Requests can't overlap.** The handler is synchronous, so two requests with the same key run one after the other. The second always sees what the first stored.
- **`409 conflict` already exists.** `POST /projects` uses it for a duplicate name. It's the obvious match if a reused key gets rejected, but status codes belong to the third ticket, so this one only decides *whether* to reject.
- **Row errors depend only on the file.** Whether a row has errors comes from the `csv` string alone. Request-level checks (project exists, header, data rows) come from the request alone. So sending the same rejected request again always gives the same rejection.

Round 1 covers everything that doesn't depend on another open question. "Same key, different body" depends on Q2 and Q3, so it comes in round 2.

---

❓ **Q1** - **Required or optional**: Is `idempotencyKey` required?

- (a) Required on every request, including dry runs.
- (b) Required on applies; optional on dry runs, which accept it and ignore it.
- (c) Optional everywhere; without a key you get no protection.

Option (c) means a retry with no key can duplicate the whole file, which is the exact thing the brief wants to prevent. Only our own web client calls this endpoint, so requiring the key costs nothing. On a dry run the key does nothing (see Q3). Rejecting a dry run without a key would just be friction: the client would have to invent a key to check a file.

➡️ (b). An apply without a key is a request-level `400`. A dry run may include a key or leave it out, and the server ignores it either way.

---

❓ **Q2** - **Scope**: Is a key global, or per project?

- (a) **Global:** one key means one request. The same key with a different `projectId` counts as a reused key (the round 2 rule decides what happens then).
- (b) **Per project:** `(projectId, key)` is the identity, so the same key can run one apply in each project.

Per project quietly allows a client bug: the client reuses a key by mistake and imports into a second project without any warning. Global turns that into a visible error. The client creates its keys itself, so keeping them unique costs nothing.

➡️ (a), global.

---

❓ **Q3** - **What gets recorded**: Which outcomes are stored against the key?

- (a) Only a **successful apply**, meaning one that created tasks.
- (b) Also an **apply rejected for row errors**.
- (c) Also **request-level `400`s**.
- (d) Also **dry runs**, so a dry run reserves the key for a later apply.

Under ticket 01's rule, a rejected apply creates nothing. Sending it again gives the same rejection anyway, because of the third fact at the top. Recording it has no safety benefit, and it has a real cost: a user who fixes the file and applies again with the same key would get stuck on the old rejection. Recording dry runs breaks the main flow. The client dry-runs, then applies the same body with `dryRun` changed. If the dry run reserved the key, that apply would look like a reused key with a different body.

➡️ (a) only. Rejected applies, request-level `400`s and dry runs never write to the key store. A dry run also never reads it: it always checks the file fresh, even if its key was already used by an apply.

---

❓ **Q4** - **Replay content**: When an apply's key already has a recorded success, and the body matches, what comes back?

- (a) **Snapshot:** exactly the original response, meaning the tasks as they were created, even if they have been edited or deleted since. Plus a marker that this response is a replay.
- (b) **Live:** the same task ids, read again from the store, so edits show and deleted tasks drop out or are flagged.

A snapshot answers "what did *that* request create", and that is the question a retrying client is asking. It needs no lookups, can't run into deleted ids, and is easy to test exactly. A live response mixes in later changes and has to handle missing tasks.

➡️ (a). Store the original response body, return it unchanged, and add a replay marker. The marker's exact field name, and whether a replay keeps `201` or uses another status, belong to [Response bodies and status codes for every import outcome](.scratch/csv-import/issues/03-response-shapes-and-status-codes.md).

---

❓ **Q5** - **Lifetime**: Do keys never expire, and only get cleared by `reset()` or a restart?

The biggest file is about 400 rows, and three teams are onboarding, so memory isn't a concern. A time limit would add a clock and an expiry rule for no real benefit.

➡️ Yes. No expiry and no cap. Keys are cleared only by `reset()` or a restart.

--- turn: 69 s, 20 turns
--- skills loaded: grilling, domain-modeling · subagent tool calls: 0 · hook messages: 2
```

Full transcript (stream-json): `transcripts/109.jsonl.gz`
