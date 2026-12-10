# Step 1: chart the map

Step 104 of the run · Claude prompt · exit 0

## Prompt

```text
/wayfinder briefs/brief-3.md Chart the map and its tickets, then stop. We'll answer each ticket in its own session.
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"77daf2d2-546c-413f-9c0e-63795ccf9679","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid"
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"77daf2d2-546c-413f-9c0e-63795ccf9679","hook_name":"SessionStart:startup","hook_event":"SessionStart","outp
[tool] Bash cd "<taskflow>" && cat briefs/brief-3.md &&
[tool] Read {"file_path":"<scratch>
[tool] Glob {"pattern":"{*,docs/**/*,.claude/**/*.md}"}
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Bash ls -R src tests fixtures; ls -a .scratch 2>&1 | head; git branch -a
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Bash cat src/domain/task.ts src/http/respond.ts src/routes/tasks.ts src/store/memory.ts src/shared/result.ts src/server.ts do
Reading done; the brief settles nearly everything, so I'm now writing the map and three decision tickets under `.scratch/`.
[tool] Bash cat .gitignore; git check-ignore -v .scratch/x/map.md; grep -n "JSON\|400\|parse" src/http/router.ts | head
[tool] Write {"file_path":"<scratch>
[tool] Write {"file_path":"<scratch>
[tool] Write {"file_path":"<scratch>
[tool] Write {"file_path":"<scratch>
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
```

Full transcript (stream-json): `transcripts/104.jsonl.gz`
