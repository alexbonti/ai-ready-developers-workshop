# Step 2: write the spec (same session)

Step 120 of the run · Claude prompt · exit 0

## Prompt

```text
/to-spec .scratch/csv-import/map.md
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"b29b666c-ff3f-4aed-8f6c-68dc7c1fc491","hook_name":"SessionStart:resume","hook_event":"SessionStart","uuid":
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"b29b666c-ff3f-4aed-8f6c-68dc7c1fc491","hook_name":"SessionStart:resume","hook_event":"SessionStart","outpu
[tool] Glob {"pattern":"{*.md,docs/**/*.md,briefs/brief-3.md,src/**/*.ts,tests/**/*.ts,.claude/skills/**/*.md}",
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
Now the code the spec has to fit.
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Grep {"pattern":"badRequest\\(|check:rules|reset\\(","path":"<home>\\AppData\\Local\\Temp\\cl
[tool] Glob {"pattern":"{fixtures/sample-requests.http,scripts/**}","path":"<home>\\AppData\\Local\\
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Write {"file_path":"<scratch>
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
I've written the spec to `.scratch/csv-import/spec.md` with `Status: ready-for-agent`, which is how this repo's issue tracker marks the `ready-for-agent` label. I also added a link to it at the bottom of `map.md`. I haven't committed anything.

**Test seams.** The skill says to check these with you; I went ahead because the brief already decides them. There's one seam, and it already exists: the real HTTP app on a random port, with `store.reset()` before each test and store reads to check what was written, the same pattern as `tests/tasks.test.ts`. The brief says the tests call the HTTP API, so the CSV reading in the domain module gets no separate tests. If you'd rather test the CSV reading on its own, that would be a second seam.

**What the spec contains.** It turns the three resolved tickets into 36 user stories and the full request and response contract:
- the check order for dry runs and applies, and every error message;
- the shape of a row error, the plan and the summary;
- a status code for every outcome, from the dry run's `200` to the replay and the `409`;
- the new store map and the new `422` helper;
- the repo's lint rules the build has to pass;
- a list of what the tests must cover.

It points to ticket 03's example bodies as the contract rather than copying them.

**Three points I decided myself.** No ticket covered them, so they're the lines worth checking before anyone builds:
- **Whole-row errors:** the messages `row must have 3 cells` and `row has an unclosed quote`, with `field: null`.
- **Windows line endings:** a trailing `\r` is removed, so CRLF files read the same as LF files.
- **Blank lines:** a line that is empty or only whitespace counts as blank.

**Uncommitted changes.** `GLOSSARY.md` still has its changes from before this session, alongside the new `spec.md` and the `map.md` edit. Tell me if you want them committed together.

--- turn: 115 s, 22 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2
```

Full transcript (stream-json): `transcripts/120.jsonl.gz`
