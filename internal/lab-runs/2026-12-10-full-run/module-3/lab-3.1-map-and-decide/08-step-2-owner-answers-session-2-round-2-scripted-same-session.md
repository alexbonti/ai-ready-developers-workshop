# Step 2: owner answers (session 2, round 2, scripted) (same session)

Step 111 of the run · Claude prompt · exit 0

## Prompt

```text
Yes to your recommendations.
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"30af02c5-8219-41ab-8351-e91b66922b50","hook_name":"SessionStart:resume","hook_event":"SessionStart","uuid":
[HOOK EVENT] hook_progress {"type":"system","subtype":"hook_progress","hook_id":"30af02c5-8219-41ab-8351-e91b66922b50","hook_name":"SessionStart:resume","hook_event":"SessionStart","stdou
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"30af02c5-8219-41ab-8351-e91b66922b50","hook_name":"SessionStart:resume","hook_event":"SessionStart","outpu
The frontier is empty: every question in the ticket has an answer. Adding the last term to the glossary:
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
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
```

Full transcript (stream-json): `transcripts/111.jsonl.gz`
