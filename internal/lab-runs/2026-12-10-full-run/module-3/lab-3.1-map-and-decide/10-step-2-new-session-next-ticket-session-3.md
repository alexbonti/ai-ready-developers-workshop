# Step 2: new session, next ticket (session 3)

Step 113 of the run · Claude prompt · exit 0

## Prompt

```text
/wayfinder .scratch/csv-import/map.md
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"53716417-dd24-4113-9f86-61b7cf630933","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid"
[HOOK EVENT] hook_progress {"type":"system","subtype":"hook_progress","hook_id":"53716417-dd24-4113-9f86-61b7cf630933","hook_name":"SessionStart:startup","hook_event":"SessionStart","stdo
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"53716417-dd24-4113-9f86-61b7cf630933","hook_name":"SessionStart:startup","hook_event":"SessionStart","outp
[tool] Bash cd "<taskflow>" && ls -la .scratch/csv-impo
[tool] Glob {"pattern":".scratch/**/*"}
[tool] Glob {"pattern":"{AGENTS.md,CLAUDE.md,docs/**/*.md}"}
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
The map's only open ticket, "Response bodies and status codes for every import outcome", is now unblocked because its two blockers are resolved. I'll claim it before doing anything else.
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[SKILL LOADED] grilling
[SKILL LOADED] domain-modeling
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Glob {"pattern":"briefs/brief-3.md"}
[tool] Read {"file_path":"<scratch>
[tool] Grep {"pattern":"badRequest\\(|conflict\\(|notFound\\(|json\\(2|created\\(","path":"<home>\\A
[tool] Grep {"pattern":"export function|isTask|MAX_TITLE","path":"<home>\\AppData\\Local\\Temp\\clau
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
Ticket claimed. I've read the code. Two facts shape these questions:
- The router already turns invalid JSON into a `400` with `code: "bad_request"`, so that case is decided.
- Every existing error uses `bad_request`, `not_found` or `conflict`. The archive sweep returns a counts-plus-list body: `{ archived, tasks }`.

Here's round 1 for **Response bodies and status codes for every import outcome**.

❓ **Q1** - **Status codes**: Each outcome needs a status:
- dry run, clean or with row errors
- apply that creates tasks
- apply rejected for row errors
- replay
- same key with a different body
- request-level problems

For a rejected apply, the options are `400`, `422` (a new helper) or `200` with errors in the body.

➡️ My recommendation:
- **Dry run:** `200` always, because row errors are its normal answer.
- **Apply that creates tasks:** `201`, like `POST /tasks`.
- **Rejected apply:** `422`, so the client can tell "the file has bad rows" apart from "the request is malformed" by status alone. This needs one new `unprocessable` helper.
- **Replay:** `200`, because nothing was created this time.
- **Same key, different body:** `409` with `conflict`.
- **Request-level problems:** all `400`, including an unknown project, as the brief and `POST /tasks` already do.

---

❓ **Q2** - **Request-level error codes**: All request-level `400`s keep `code: "bad_request"`, with the message carrying the detail, as the existing code does. No `invalid_header`-style codes.

➡️ Yes. The only caller is our web client, which shows the message, and new codes would be the first of their kind in the API.

---

❓ **Q3** - **One row error entry**: `{ "line": 4, "field": "priority", "message": "priority must be one of low, normal, high" }`:
- **One entry per problem:** a row with a bad title and a bad date gives two entries with the same line.
- **`field`:** one of `title`, `priority` or `dueDate`. It is `null` for problems with the whole row, such as the wrong number of cells.
- **No raw row echo.**
- **Messages:** reuse the `POST /tasks` wording exactly, through `validateTaskTitle` and the priority and due-date messages.

➡️ Yes. Separate entries match the brief's "report every bad row". Leaving out the raw row keeps the body small, and the client still has the file.

---

❓ **Q4** - **Body for dry runs and applies**: All import outcomes that aren't errors share one envelope with fixed keys:

```json
{ "dryRun": true, "summary": { "rows": 3, "valid": 2, "invalid": 1 },
  "plan": [ { "line": 2, "title": "…", "priority": "normal", "dueDate": null } ],
  "created": [], "errors": [ … ] }
```

- **Dry run:** `plan` and `errors` filled, `created` empty.
- **Successful apply:** `created` holds the full task records, `plan` is filled, `errors` is empty.
- **Rejected apply (`422`):** the same envelope with `created` empty. It is not the `{ error }` shape, because the brief keeps that shape for request-level errors with no row report.

➡️ Yes: one shape for every non-error answer, so the client parses one thing.

---

❓ **Q5** - **Replay marker**: Every apply response carries `"replayed": false`. A replay returns the stored body unchanged except `"replayed": true`, with status `200`. The marker goes in the body, not a header.

➡️ Yes. A body field is easier for the web client and tests to read, and it is always present.

---

❓ **Q6** - **Messages for the new request-level errors**:
- `projectId is required`
- `csv is required`
- `dryRun must be a boolean`
- `idempotencyKey is required for an apply`
- `unknown project: <id>` (same as `POST /tasks`)
- `header must be exactly title, priority, dueDate`
- `csv has no data rows`
- `409`: `idempotencyKey "<key>" was already used with a different project or file`

Imports do **not** accept the legacy `project_id` alias, which exists only for an old mobile build.

➡️ Yes to all of the above.

--- turn: 82 s, 24 turns
--- skills loaded: grilling, domain-modeling · subagent tool calls: 0 · hook messages: 3
--- permission denials:
  Bash {"command":"cd \"<taskflow>\" && ls -la .scratch/csv-import/ 2>
```

Full transcript (stream-json): `transcripts/113.jsonl.gz`
