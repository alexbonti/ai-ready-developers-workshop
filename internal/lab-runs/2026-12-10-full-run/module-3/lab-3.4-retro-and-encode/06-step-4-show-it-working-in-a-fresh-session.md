# Step 4: show it working in a fresh session

Step 139 of the run · Claude prompt · exit 0

## Prompt

```text
Run the project's checks the way this repo expects, and tell me what you relied on to know how.
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"020de6f7-1905-4a40-b5a3-ac7908e411fd","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid"
[HOOK EVENT] hook_progress {"type":"system","subtype":"hook_progress","hook_id":"020de6f7-1905-4a40-b5a3-ac7908e411fd","hook_name":"SessionStart:startup","hook_event":"SessionStart","stdo
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"020de6f7-1905-4a40-b5a3-ac7908e411fd","hook_name":"SessionStart:startup","hook_event":"SessionStart","outp
[tool] Bash cd "<taskflow>" && ls -a && cat AGENTS.md C
[tool] Glob {"pattern":"*"}
[tool] Glob {"pattern":".claude/**"}
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[HOOK] 1 { 2 "permissions": { 3 "deny": [ 4 "Bash(git push:*)", 5 "Bash(rm -rf:*)", 6 "Read(.env)", 7 "Read(workbooks/**)", 8 "Bash(git reset --hard:*)" 9 ], 10 "ask":
[tool] Bash cd "<taskflow>" && npm run check 2>&1
[tool] Bash cd "<taskflow>" && git diff .claude/setting
I ran `npm run check` and everything passed.

| Step | Script | Result |
|---|---|---|
| Typecheck | `tsc --noEmit` | No errors |
| Repo rules | `node scripts/check-rules.mjs` | All 4 rules pass: no `console.log`, no `as` assertions outside `src/shared`, comment ratio 9.3% (limit 15%), every TODO has an owner |
| Tests | `vitest run --dir tests` | 46 of 46 passed across 5 files |

**How I knew which command to run:**

1. **`package.json`** has a `check` script that runs typecheck, then the rules check, then the tests. This was the main source.
2. **`.claude/settings.json`** has a Stop hook that runs `npm run check >&2 || exit 2`, so a session can't finish while it fails. That confirms `check` is the gate this repo expects. This part of the file is already committed; the only uncommitted change there is an added `git reset --keep` permission.
3. **There's no `AGENTS.md` or `CLAUDE.md` in the repo**, so nothing overrides the above. I didn't read the founder handbook's testing page because your rule is that the repo's own config wins over it.

**What I didn't rely on:** the README. It's out of date in ways that would mislead:
- It says `npm run tests`, but that script doesn't exist. The real one is `npm test` (or `npm run check` for everything).
- It says Node 18+, but `package.json` requires Node 22 or newer.
- It describes SQLite storage, but `docs/adr/0001-in-memory-store.md` records an in-memory store.
- It doesn't list `check` or `check:rules` at all.

I can fix the README if you want; it's a small doc-only change.

--- turn: 33 s, 9 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 4
--- permission denials:
  Bash {"command":"cd \"<taskflow>\" && ls -a && cat AGENTS.md CLAUDE.
```

Full transcript (stream-json): `transcripts/139.jsonl.gz`
