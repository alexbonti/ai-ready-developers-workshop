# Lab 2.8 · Split and PR: the conversation

Every prompt (typed by the attendee, or a scripted answer) and what Claude said back, in order.
Tool calls are left out; the step pages and transcripts have them.

## Step 2: split

**Prompt:**

```text
Apply fixtures/agent-dump.patch and split only the patch files into commits, one concern each. Every commit must pass npm run check on its own. Show me the plan before you commit.
```

**Claude:**

The backup copy was denied. I don't need it, since the patch file can recreate the final state, so I'll skip it. Now the intermediate version of the route, without idempotency:
Now the intermediate test file: drop `resetImports` and the two idempotency tests.
const fs=requi
Commit 3's test diff adds lines only. Now I'll run the full check on the state after commit 2:
I haven't committed anything yet. Here's the plan.

## Plan: 3 commits on `split-dump`

| # | Subject | Files | Tests | `npm run check` |
|---|---|---|---|---|
| 1 | `add CSV parsing and import planning` | `src/domain/import.ts`, as in the patch | none yet; this module isn't used until commit 2 | will run before committing |
| 2 | `add POST /imports with dry run` | `src/routes/import.ts` without idempotency, the `src/server.ts` registration, `tests/import.test.ts` with 7 tests | dry run, apply, row errors with line numbers, unknown or missing project, empty CSV, quoted commas | **passed**: 31 tests, all rules pass |
| 3 | `replay imports by idempotency key` | adds the `completedImports` map and `resetImports` to the route, plus 2 idempotency tests | replay doesn't create duplicates; a dry run doesn't use up the key | the full patch already **passed** (33 tests) |

After commit 3, all four files match the patch exactly.

**What I had to decide:**
- **Commits 2 and 3 use in-between versions I wrote.** They aren't in the patch. Commit 3's diff only adds lines, and `tests/import.test.ts` only gains the two tests and the `resetImports()` call. The working tree is currently in the commit-2 state.
- **The response includes `replayed: false` from commit 2 on.** That keeps the response shape the same across commits. Otherwise a test assertion would have to change in commit 3, and AGENTS.md says not to edit tests to make a change pass.
- **Commit 1 has no tests of its own.** All tests in the patch go through HTTP, and you asked me to split only the patch's files, so I didn't add unit tests. If you'd rather not have untested code in a commit, I can merge commits 1 and 2 into one.

**Kept out of the commits:**
- `.claude/settings.json` has an uncommitted local change that removes the `ask` rule for `git commit`. It isn't part of the patch, so I'll leave it unstaged.
- I left a stray copy, `../split-final/import.ts`, outside the repo after a failed backup. It isn't tracked and is safe to delete.

**Problems in the patch itself (I didn't change these, since you only asked for a split):**
- **Idempotency keys aren't tied to the request.** Reusing a key with a different project or CSV returns 200 with the earlier tasks and `replayed: true`. The new import is silently dropped.
- **A production comment in `src/routes/import.ts` refers to the test suite.**
- **`if (priority !== null)` in `planImport` is redundant.**
- **The new endpoint isn't documented.** AGENTS.md asks for new endpoints to be documented in `fixtures/sample-requests.http`.

Should I go ahead with the 3 commits, or merge 1 and 2? I'll run `npm run check` before each commit and stop if any fails.

--- turn: 125 s, 10 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 3
--- permission denials:
  Bash {"command":"cd \"<taskflow>\" && rm -rf ../split-final && mkdir

---

## Step 2: go (same session)

**Prompt:**

```text
Go.
```

**Claude:**

Now I'll restore the patch's final versions of the route and test file for commit 3:
const fs=requi
The patch is now three commits on `split-dump`, and `npm run check` passed before each one:

| Commit | Subject | Check result |
|---|---|---|
| `9689f0e` | add CSV parsing and import planning | passed (24 tests) |
| `3b7eb6c` | add POST /imports with dry run | passed (31 tests) |
| `8505819` | replay imports by idempotency key | passed (33 tests) |

The final code matches the patch exactly: reverse-applying `fixtures/agent-dump.patch` against it succeeds.

- **Unstaged:** your local `.claude/settings.json` change is still there and wasn't committed.
- **Not pushed:** the three commits are local only.
- **Stash:** to check commit 1 without the other files, I set them aside in a stash and brought them back afterwards. The stash list is empty again.
- **Stray file:** `../split-final/import.ts`, outside the repo, can still be deleted.

The problems I flagged in the patch are still in the code; I didn't fix them. The most important is that an idempotency key isn't tied to its request, so a different import sent with a reused key is silently dropped. The new endpoint also isn't documented in `fixtures/sample-requests.http`.

--- turn: 51 s, 6 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---

## Step 3: write the PR (same session)

**Prompt:**

```text
/pr
```

**Claude:**

For the Evidence section I'll send the same request to `main` and to this branch:
The command produced no output at all, so it hung before the first probe. I'll stop it and check what state it left behind.
Got the evidence. Cleaning up the temporary worktree and probe script:
## Summary

Adds `POST /imports`, which creates Tasks in a Project from a CSV. A dry run returns the checked plan and writes nothing. An applied import is all-or-nothing.

```text
POST /imports { projectId, csv, dryRun?, idempotencyKey? }
  validate body, Project must exist             → 400 on failure
  planImport(csv)                                 src/domain/import.ts
    parseCsv      quoted fields, "" escapes, CRLF
    check header  title,priority,dueDate
    check every row, collect errors by line number
  dryRun                                          → 200 { plan }
  plan has errors                                 → 400 invalid_import + every row error, no writes
  idempotencyKey seen before                      → 200 { replayed: true, original Tasks }
  save Tasks, record key                          → 201 { created, Tasks }
```

```diff
 src/
 ├── domain/
+│   └── import.ts     # CSV parsing + import plan
 ├── routes/
+│   └── import.ts     # POST /imports, idempotency replay
 └── server.ts         # registers importRoutes
 tests/
+└── import.test.ts    # 9 end-to-end tests
```

There are three commits, each covering one thing, and each passes `npm run check` on its own: parse and plan, then the endpoint with dry run, then idempotency replay.

## Evidence

- **Before (`main`):** the same request twice, with `idempotencyKey: "k1"`:
  ```text
  apply  -> 404 {"error":{"code":"not_found","message":"no route for POST /imports"}}
  replay -> 404 {"error":{"code":"not_found","message":"no route for POST /imports"}}
  ```
  **After (this branch):**
  ```text
  apply  -> 201 {"dryRun":false,"created":2,"replayed":false,"tasks":[{"id":"tsk_90acde25",...},{"id":"tsk_48520b85",...}]}
  replay -> 200 {"dryRun":false,"created":0,"replayed":true,"tasks":[{"id":"tsk_90acde25",...},{"id":"tsk_48520b85",...}]}
  ```
- **`npm run check`:** went from 24 passing tests to 33 passing tests, and all rules pass. The new tests cover:
  ```text
  dry run reports the plan and writes no Tasks
  invalid rows → 400, errors at lines [2, 4], no Tasks written
  replayed key → 200 replayed, still 2 Tasks
  dry run does not use up the key
  quoted comma stays inside the title; empty CSV → plan error at line 1
  unknown or missing projectId → 400
  ```

## Merge Danger

**Door:** two-way

Only adds things: a new route and a new module. There are no schema or storage changes, and existing routes are untouched. Reverting removes it cleanly.

**Blast Radius:** contained

- **A reused idempotency key drops the new import without saying so.** The key isn't tied to the Project or the CSV. A second import with the same key but different content returns the first import's Tasks with `replayed: true` and creates nothing.
- **The list of used keys only grows.** Keys are kept in memory for the life of the process with no limit, and they're lost on restart, just like the store.
- **A dry run of a bad CSV returns 200.** The response body has `plan.ok: false`, so clients must check `plan.ok` instead of the status code.
- **The endpoint isn't documented** in `fixtures/sample-requests.http`, which AGENTS.md asks for.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

---

To get the before/after output, I sent the same import twice to `main` and to this branch, using a temporary worktree of `main` that I've since removed. I haven't pushed the branch or opened the PR. Say the word and I'll push `split-dump` and open the PR against `main` with this body.

--- turn: 186 s, 10 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---
