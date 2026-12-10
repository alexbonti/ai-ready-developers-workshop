# Lab 3.1 · Map and decide: the conversation

Every prompt (typed by the attendee, or a scripted answer) and what Claude said back, in order.
Tool calls are left out; the step pages and transcripts have them.

## Step 1: chart the map

**Prompt:**

```text
/wayfinder briefs/brief-3.md Chart the map and its tickets, then stop. We'll answer each ticket in its own session.
```

**Claude:**

Reading done; the brief settles nearly everything, so I'm now writing the map and three decision tickets under `.scratch/`.
I've charted the CSV bulk import map with three decision tickets and stopped there. Nothing is resolved yet, and no research ran because there are no research tickets.

**The map** is `.scratch/csv-import/map.md`.
- **Destination:** the brief's three open questions get decided, so `/to-spec` can write the build spec without asking anyone anything.
- **Notes:** tell each session what to read first (glossary, ADR 0001, the response helpers, the `POST /tasks` route, the store) and that every ticket uses grilling plus domain-modeling. They also list what is fixed by the brief's "Already settled" section and say not to reopen it.
- **Not yet specified:** empty. The brief settles everything else.
- **Out of scope:** building the endpoint itself, keys that survive a restart or work across servers, following outside idempotency or CSV standards, and imports much bigger than about 400 rows.

**The tickets** are all grilling, so each needs you in the session:

| # | Ticket | Blocked by |
|---|---|---|
| 01 | What happens to the valid rows when an apply has invalid rows | — (frontier) |
| 02 | What the idempotency key protects against and what a replay returns | 01 |
| 03 | Response bodies and status codes for every import outcome | 01, 02 |

They form a straight chain. Whether a rejected apply gets recorded against its key depends on the answer to 01. The response shapes in 03 need both earlier answers.

**What I did differently from the skill:**
- **No questions to you while charting.** The skill normally asks you questions first to pin down the destination and survey what's open. I skipped that because the brief already names the three open questions and forbids opening others. If the destination is wrong, tell me and I'll redraw it.
- **No research tickets.** The brief says not to look anything up, and its only caller is our own web client, so outside standards don't apply.
- **Not committed.** `.scratch/` is gitignored, so the map and tickets exist only in your working tree.
- **Handbook not used.** I didn't read the founder handbook. The brief says anything it doesn't cover follows the existing code, so the API-style pages there would only add questions it rules out.

There's an existing `fixtures/csv-import/map/` in the repo that looks like a worked example of this same effort. I deliberately didn't read it, and the map's Notes tell each session not to treat it as decisions already made.

To start, run `/wayfinder .scratch/csv-import/map.md`. It will pick up ticket 01.

--- turn: 81 s, 17 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2
--- permission denials:
  Bash {"command":"cd \"<taskflow>\" && cat briefs/brief-3.md && ls -a

---

## Step 2: new session, next ticket (session 1)

**Prompt:**

```text
/wayfinder .scratch/csv-import/map.md
```

*Skills loaded: grilling, domain-modeling*

**Claude:**

I've claimed ticket "What happens to the valid rows when an apply has invalid rows". Next I'm reading the brief and the code the map's Notes point to, then I'll ask you the first round of questions.
I've claimed **What happens to the valid rows when an apply has invalid rows**, the only ticket that isn't blocked. I read the brief, `GLOSSARY.md`, ADR 0001, `src/store/memory.ts`, `src/routes/tasks.ts` and `src/domain/task.ts`.

Three things in the code shape the questions:
- The `POST /tasks` handler is synchronous.
- `buildTask` can't throw.
- `saveTask` is a plain `Map.set`.

So in a single Node process, nothing else can run between writes in one handler.

Here is round 1. One question waits for a later round: whether a file where every row is invalid behaves like the mixed case. Its answer depends on Q1.

❓ **Q1** - **Policy for an apply with invalid rows**: When a request without `dryRun` has both valid and invalid rows, the options are:
- **All or nothing:** create no tasks and return the row report.
- **Partial:** create the valid rows and report the invalid ones.
- **Caller's choice:** a body flag picks one of the two.

Why I lean toward all or nothing:
- **Retries are safe with partial off.** The brief allows duplicate titles. Under partial, someone who fixes two bad rows and re-sends the whole spreadsheet silently gets duplicates of every row that already went in. Their only safe move is to cut a new file holding just the failed rows. Under all or nothing, they fix the file and send it again.
- **It matches the brief's wording.** "Create the tasks from the plan in one go" reads as a single, whole write.
- **The dry run already covers the "show me first" need.** The web client can dry-run, show the errors, and apply only once the file is clean. That makes a caller's-choice flag extra surface with no caller asking for it.
- **The idempotency ticket gets simpler.** A rejected apply creates nothing, so there's no half-done result to store against a key.

➡️ All or nothing. If any row is invalid, the apply creates no tasks and returns the row report. No caller's-choice flag.

---

❓ **Q2** - **What "in one go" requires**: Does creating the tasks "in one go" need any guarantee beyond running in the same synchronous handler? Examples would be a new store method like `saveTasks(tasks)`, or rollback if a write fails partway through.

The facts:
- Node runs the handler to completion with no `await`, so no other request can interleave.
- `buildTask` and `saveTask` can't fail partway through.

The only real rule is about order: validate every row and build the whole plan before the first `saveTask`.

➡️ No extra guarantee and no new store method. The rule is: parse and validate every row first, then call `saveTask` once per planned task in the same synchronous handler, with no `await` between validating and writing. The existing store interface is enough.

---

❓ **Q3** - **What a plan is**: Is the **plan** only the valid rows, or every row marked valid or invalid?

➡️ The plan is only the tasks the import would create. It has one entry per valid row, in file order, carrying:
- the row's line number;
- the values as they would be saved: title trimmed, empty priority turned into `normal`, empty due date turned into `null`.

Invalid rows never appear in the plan. They appear only as **row errors**, reported separately. A dry run returns the plan and the row errors. A clean apply creates exactly the plan.

---

If you say yes to all three, I'll do the following:
- Add **Plan**, **Row error**, **Dry run** and **Apply** to `GLOSSARY.md`.
- Ask the all-invalid-file question in round 2. Under all or nothing it becomes just another case of "any invalid row, so no tasks created".
- Then record the answer, close the ticket and update the map.

--- turn: 54 s, 20 turns
--- skills loaded: grilling, domain-modeling · subagent tool calls: 0 · hook messages: 3
--- permission denials:
  Bash {"command":"cd \"<taskflow>\" && ls -R .scratch/csv-import && c

---

## Step 2: owner answers (session 1, round 1, scripted) (same session)

**Prompt:**

```text
Yes to your recommendations.
```

**Claude:**

I've added **Import**, **Dry run**, **Apply**, **Plan** and **Row error** to `GLOSSARY.md`. I left out anything about response shape; that belongs to ticket 03.

Round 2 covers the one question that was waiting on Q1:

❓ **Q4** - **A file where every row is invalid**: Does an apply on a file where every data row has an error behave exactly like the mixed case? That means no tasks created and the row report returned, with no special status or body.

This is a different case from the brief's settled "file with no data rows" `400`. That `400` is for a file that has only a header, or only a header and blank lines, because blank lines are skipped. A file that has data rows, all of them invalid, is not a request-level error. It gets row errors like any other file with bad rows.

A dry run on such a file returns an empty plan plus one row error per invalid row.

➡️ Yes, it's the same as the mixed case. "Every row invalid" is just "at least one row invalid", so no special handling is needed. Only a file with no data rows at all gets the request-level `400`.

If you say yes, the design tree is empty. I'll write the answer into the ticket, mark it resolved and add the entry to the map's Decisions so far.

--- turn: 22 s, 3 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---

## Step 2: owner answers (session 1, round 2, scripted) (same session)

**Prompt:**

```text
Yes to your recommendations.
```

**Claude:**

I resolved the ticket **What happens to the valid rows when an apply has invalid rows**. The answer is: **an apply is all or nothing.**

- **The rule:** if any row is invalid, the apply creates no tasks and returns the row report. There's no flag for the caller to ask for a partial apply instead.
- **Every row invalid:** treated the same as a file with some invalid rows. This is different from the brief's `400` for a file with no data rows at all.
- **"In one go":** needs nothing beyond checking every row before the first task is saved, all inside the same synchronous handler. No new store method and no rollback.
- **The plan:** only the valid rows, in file order. Each entry has its line number and the values the task would be saved with: title trimmed, empty priority as `normal`, empty due date as `null`.

**What changed:**
- `.scratch/csv-import/issues/01-partial-apply-policy.md` has the full answer under `## Answer` and is marked `resolved`.
- `.scratch/csv-import/map.md` has a new line under Decisions so far.
- `GLOSSARY.md` has five new terms: Import, Dry run, Apply, Plan and Row error.

No new questions came up and nothing turned out to be out of scope, so I created no tickets and the map's open-question list stays empty. The other two tickets still fit this answer as written.

**Next:** **What the idempotency key protects against and what a replay returns** is no longer blocked. Run `/wayfinder .scratch/csv-import/map.md` again to work it.

I haven't committed anything. Only `GLOSSARY.md` shows up as changed in git, so `.scratch/` looks ignored, which means the ticket and map edits won't be in a commit.

--- turn: 29 s, 4 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 3

---

## Step 2: new session, next ticket (session 2)

**Prompt:**

```text
/wayfinder .scratch/csv-import/map.md
```

*Skills loaded: grilling, domain-modeling*

**Claude:**

Ticket 01 is resolved, so the frontier is **What the idempotency key protects against and what a replay returns**. Claiming it before any work.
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

---

## Step 2: owner answers (session 2, round 1, scripted) (same session)

**Prompt:**

```text
Yes to your recommendations.
```

**Claude:**

Round 2. With keys global and only successful applies recorded, these questions are now open.

---

❓ **Q6** - **Same key, different body**: An apply arrives with a key that's already used, but its body doesn't match the recorded apply. What happens?

- (a) **Replay anyway:** return the stored result.
- (b) **Reject:** a request-level error, nothing created, nothing changed in the key store.
- (c) **Treat as new:** run the apply normally.

Option (a) hides a client bug: the user imported file B and is told it worked, with file A's tasks. Option (c) makes the key meaningless. Option (b) makes the bug visible.

➡️ (b), reject. The status and error `code` go to the third ticket, with `409` / `conflict` from the existing helper as the natural choice.

---

❓ **Q7** - **What counts as "the same body"**: How are two applies compared?

- (a) **Exact:** `projectId` is equal, and the `csv` string matches character for character. No changes to line endings, trailing newlines or whitespace before comparing.
- (b) **Normalised:** compare after normalising line endings or trimming.
- (c) **Same plan:** two files that parse to the same plan count as the same.

Only applies are ever compared, so `dryRun` is never part of the comparison (it's always false or missing). A retrying client sends back the string it already has, so exact matching never gives a false mismatch in practice. Options (b) and (c) add rules for problems that don't happen.

➡️ (a). The same means the same `projectId` and the same `csv` string. Nothing else in the body counts, and the key itself is what was looked up.

---

❓ **Q8** - **When the key is checked**: Where does the key lookup sit in an apply's checks?

The order I suggest:

1. Body-shape `400`s: not JSON, or a missing or malformed `projectId`, `csv` or `idempotencyKey`.
2. **Key lookup.** If it matches, return the replay. If it doesn't match, reject (Q6).
3. Everything else: unknown project, header, no data rows, row errors, then create the tasks.

The alternative is to validate everything first and check the key last. On a match, that gives the same answer either way: the request already passed every check once, and its project can't have disappeared. On a mismatch, it changes the answer. A reused key with a bad file would get row errors instead of "this key was already used for something else". That would send the user off fixing the file when the real problem is the key.

➡️ Yes, that order. Body shape first, then the key, then the rest. A replay returns the stored result without parsing the file again.

--- turn: 30 s, 3 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 3

---

## Step 2: owner answers (session 2, round 2, scripted) (same session)

**Prompt:**

```text
Yes to your recommendations.
```

**Claude:**

The frontier is empty: every question in the ticket has an answer. Adding the last term to the glossary:
**What the idempotency key protects against and what a replay returns** is decided. Here is what I'll record as its answer:

- **Required on applies only.** An apply without a key is a request-level `400`. A dry run can include a key or leave it out; the server never reads or stores it there.
- **Keys are global.** One key stands for one apply, across all projects.
- **Only a successful apply uses up a key.** A rejected apply, a request-level `400` or a dry run never writes a key.
- **Same key, different body is rejected.** Nothing is created. "Same" means the same `projectId` and a `csv` string that matches character for character.
- **The order of checks:**
  1. Body-shape `400`s.
  2. The key lookup: a matching key returns the replay, a non-matching one is rejected.
  3. Everything else: unknown project, header, no data rows, row errors, then creating the tasks.

  A replay doesn't parse the file again.
- **A replay returns a snapshot.** It's the original response unchanged, plus a marker that it's a replay. The tasks are shown as they were created, even if they've been edited or deleted since.
- **Keys never expire.** Only `reset()` or a restart clears them.
- **No race to handle.** The handler is synchronous, so two requests with the same key can't overlap.

Handed to **Response bodies and status codes for every import outcome**:
- the status and error `code` for a key used with a different body (`409`/`conflict` is the obvious choice);
- the replay marker's field name, and the status a replay returns;
- the wording of the `400` for a missing key.

I added **Idempotency key** and **Replay** to `GLOSSARY.md`. This doesn't need an ADR: it's easy to reverse, and the brief says no new ADR.

Is that what we agreed? If yes, I'll write the answer into the ticket, mark it resolved, and add it to the map's Decisions so far. The response-shape ticket will then be the only open one, and nothing will be blocking it.

--- turn: 24 s, 2 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 3

---

## Step 2: owner answers (session 2, round 3, scripted) (same session)

**Prompt:**

```text
Yes to your recommendations.
```

**Claude:**

I've written the answer into **What the idempotency key protects against and what a replay returns** and marked it resolved. Its one-line gist is now in the map's Decisions so far, and **Idempotency key** and **Replay** are in `GLOSSARY.md`.

Nothing else on the map needed to change. No new tickets came up, Not yet specified is still empty, and nothing was ruled out of scope. The three points this ticket hands on are listed at the end of its answer: the status and error `code` for a key used with a different body, the replay marker's field name and status, and the message for a missing key. The response-shape ticket already asks for the replay and key-conflict cases, so I didn't edit it.

**Response bodies and status codes for every import outcome** is now the only open ticket, and both tickets that blocked it are resolved. It's the last decision before `/to-spec`. Run `/wayfinder .scratch/csv-import/map.md` again to take it in a new session.

Nothing is committed. `GLOSSARY.md` and the files under `.scratch/csv-import/` have uncommitted changes, including this ticket's two glossary terms and the earlier ones from the partial-apply ticket.

--- turn: 28 s, 4 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 3

---

## Step 2: new session, next ticket (session 3)

**Prompt:**

```text
/wayfinder .scratch/csv-import/map.md
```

*Skills loaded: grilling, domain-modeling*

**Claude:**

The map's only open ticket, "Response bodies and status codes for every import outcome", is now unblocked because its two blockers are resolved. I'll claim it before doing anything else.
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

---

## Step 2: owner answers (session 3, round 1, scripted) (same session)

**Prompt:**

```text
Yes to your recommendations.
```

**Claude:**

All six are settled. Before I write this into the ticket, a few details follow from your answers or from the code. Here they are, so nothing is assumed without you seeing it:

❓ **Q7** - **Leftover details**:
- **What counts as an apply:** a missing `dryRun` or `dryRun: false` means apply. A `dryRun` that isn't a boolean gets `dryRun must be a boolean`.
- **Empty strings:** `readString` accepts an empty string.
  - An empty `idempotencyKey` (`""`) on an apply is treated as missing and gets the "required" message.
  - An empty `projectId` becomes `unknown project: `, as in `POST /tasks`.
  - An empty `csv` fails the header check.
- **Summary counts:**
  - `rows` is the number of data rows, not counting blank lines.
  - `invalid` is the number of rows that have at least one error, not the number of errors.
  - `valid` equals `plan.length`.
- **Check order for a dry run:**
  1. Body shape.
  2. Project.
  3. Header.
  4. No data rows.
  5. Row errors.

  An apply checks the same things, with the key lookup between steps 1 and 2, as the idempotency ticket decided.
- **What a replay returns:** the body stored for a key is exactly the original `201` body. It is returned with `replayed` set to `true` and status `200`. Its `created` tasks are the original records, as they were when created.

➡️ Yes to all.

If you say yes, I'll write one example body per outcome into the ticket, resolve it, update the map and the glossary, and close out the map. This is the last ticket, so the route will be clear for `/to-spec`.

--- turn: 23 s, 2 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---

## Step 2: owner answers (session 3, round 2, scripted) (same session)

**Prompt:**

```text
Yes to your recommendations.
```

**Claude:**

Now the map and glossary.
**Response bodies and status codes for every import outcome** is resolved. All three tickets on the CSV bulk import map are now closed, so the way to the destination is clear and `/to-spec` can write the build spec without asking anyone anything.

What we decided:
- **Status codes:**

  | Outcome | Status | Error code |
  | --- | --- | --- |
  | Dry run | `200` | |
  | Apply that creates tasks | `201` | |
  | Apply rejected for row errors | `422` | |
  | Replay | `200`, with `replayed: true` | |
  | Same key with a different project or file | `409` | `conflict` |
  | Any request-level problem, including an unknown project | `400` | `bad_request` |

  The `422` needs one new helper in `src/http/respond.ts`.
- **One body shape:** every outcome that isn't an error returns `{ dryRun, summary, plan, created, errors, replayed? }`. A replay sends back the stored `201` body with `replayed` set to `true`.
- **Row errors:** one entry per problem, shaped `{ line, field, message }`. `field` is `null` when the problem is with the whole row, and the messages reuse the `POST /tasks` wording.
- **Error messages:** one for each request-level `400` and one for the `409`. Imports don't accept the legacy `project_id` alias.

The answer in `.scratch/csv-import/issues/03-response-shapes-and-status-codes.md` has one example body for each outcome, ready for the spec and tests to copy.

One small inconsistency to check: you agreed that apply responses carry `replayed`, so dry runs don't. That means a dry-run body has one key fewer than an apply body. If you'd rather every body has the same keys, add `"replayed": false` to dry runs before running `/to-spec`.

I also updated:
- **The map** (`.scratch/csv-import/map.md`): it now lists this decision, and "Not yet specified" says the route is clear.
- **`GLOSSARY.md`**: I added **Rejected apply** and made **Row error** say that one row can have several. There's no ADR, because the brief rules one out.

`.scratch/` doesn't show up in `git status`, so only `GLOSSARY.md` appears as changed, and that file already had uncommitted edits from the earlier tickets. I haven't committed anything. Say if you want it committed.

--- turn: 78 s, 11 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---
