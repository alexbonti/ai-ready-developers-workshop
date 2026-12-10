# Step 2: owner answers (session 3, round 2, scripted) (same session)

Step 115 of the run · Claude prompt · exit 0

## Prompt

```text
Yes to your recommendations.
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"be6ea47d-c9d2-42f3-824c-3475ae03dd3c","hook_name":"SessionStart:resume","hook_event":"SessionStart","uuid":
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"be6ea47d-c9d2-42f3-824c-3475ae03dd3c","hook_name":"SessionStart:resume","hook_event":"SessionStart","outpu
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Bash cat >> "<taskflow>/.scratch/csv-import/issu
[tool] Grep {"pattern":"path:","path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\\scratc
[tool] Bash cd "<taskflow>" && sed -n 20,24p src/routes
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
Now the map and glossary.
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Bash cd "<taskflow>" && git status --short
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
```

Full transcript (stream-json): `transcripts/115.jsonl.gz`
