# Lab 2.4 · Test-first slice: the conversation

Every prompt (typed by the attendee, or a scripted answer) and what Claude said back, in order.
Tool calls are left out; the step pages and transcripts have them.

## Step 2: build

**Prompt:**

```text
/tdd Save a filter, then GET /tasks?filter=<id> returns only the tasks it matches.
```

**Claude:**

Before I write any test, the TDD skill asks me to confirm with you where the tests go. I've read `GLOSSARY.md`, ADR 0003, `AGENTS.md` and the task routes and tests. I also read the handbook's testing page (`04-engineering/testing-strategy.md`). Its rule "test what the real client does" matches the repo's own policy: start the real app and call it with `fetch`. I'm following both.

## Proposed seams

The public interface is the HTTP API, so every test calls the running app over HTTP. No test reads the store directly, and no test mocks anything.

| # | Seam | What it catches | What it misses |
|---|---|---|---|
| 1 | **Save, then apply:** `POST /saved-filters` with `{name, criteria: {status}}`, then `GET /tasks?filter=<id>` returns only the matching tasks | The core path: the filter is stored, found by its id, and its criteria are applied. This is your request and the first slice. | Bad input, and `projectId` criteria |
| 2 | **`GET /tasks?filter=` errors:** an unknown or empty id returns `400`, and `filter` sent with `status` or `projectId` returns `400` | The ADR rules for applying a filter, so a bad id can't quietly return every task | How saved criteria are checked |
| 3 | **`POST /saved-filters` checks:** empty `criteria`, an unknown key, a bad `status` or an unknown `projectId` return `400`. A duplicate name returns `409`. | That saving reuses the `GET /tasks` criteria checks (ADR: "same parser") | Applying the filter |
| 4 | **Applying works out tasks afresh:** a task created or changed after the filter was saved shows up when the filter is applied. Archived tasks still match. | The ADR rule that a filter stores criteria, not results | — |

## Order

One test, then just enough code to pass it, then the next: 1 → 2 → 3 → 4. Slice 1 adds the saved-filter store methods, the new routes and the `filter` branch on `GET /tasks`. I'll pull the criteria parser out of the current `GET /tasks` handler only when slice 3 needs it, not before.

## Questions

1. **Are seams 1–4 right?** Should I drop or add any?
2. **`GET /saved-filters`** is in the ADR's first slice but not in your request. Should I add it as seam 5, or leave it for later?
3. **New file:** I plan to put these tests in a new `tests/saved-filters.test.ts` and leave `tests/tasks.test.ts` alone. Is that OK?

One more thing: `AGENTS.md` says to run `npm run lint` and `npm run tests`, but `package.json` has neither script (it has `test` and `check`). I'll use `npm test`, `npm run typecheck` and `npm run check:rules` unless you say otherwise.

--- turn: 27 s, 5 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 3

---

## Step 2: the seam answer (same session)

**Prompt:**

```text
Take your recommendation.
```

**Claude:**

Slice 1, red: the save-then-apply test.
Red for the right reason: `POST /saved-filters` has no route yet. Now the minimum code to make it pass.
Slice 1 is green. Slice 2, red: an unknown filter id must return `400`. Right now it falls through and returns every task.
Next, still slice 2: `filter` sent together with `status` or `projectId` must return `400`.
Slice 2 is green. Slice 3, red: saving must reject criteria that `GET /tasks` would not accept.
Two of the cases fail. A blank name is already rejected by the slice 1 code.
Slice 3 is green. Slice 4: a saved filter works out its tasks each time it is applied. Tasks created after saving must show up, and archived tasks still match.
This test passed the first time it ran, so it hasn't been red yet. To show it can fail, I'll make two deliberate temporary bugs and run it against each. First, hide archived tasks:
You can now save a filter and apply it: `POST /saved-filters` stores it, and `GET /tasks?filter=<id>` returns only the tasks it matches. All four agreed seams are built and tested. `npm run check` passes: types, repository rules, and all 38 tests, 14 of them new in `tests/saved-filters.test.ts`. Nothing is committed yet.

**What the tests cover, all through the running app over HTTP:**
1. **Save, then apply:** a saved filter returns only the tasks it matches, and its id starts with `flt_`.
2. **Applying a filter:** an unknown or empty filter id returns `400` instead of listing every task. So does sending `filter` together with `status` or `projectId`, as ADR 0003 asks until the precedence rule is decided.
3. **Saving a filter:** empty criteria, an unknown criteria key, a bad `status`, a project that doesn't exist, or criteria that aren't an object return `400`. So does a blank name, or one over 120 characters. A duplicate name returns `409`, the same rule as project names.
4. **Worked out afresh:** a task created after the filter was saved shows up, a task that stops matching drops out, and archived tasks still appear.

**Things to know:**
- **Shared parser:** saving and `GET /tasks` now check criteria with the same code, in the new `src/domain/criteria.ts`, as ADR 0003 requires. I moved it out when slice 3 needed it. `GET /tasks` behaves as before, and its existing tests still pass.
- **Unknown keys:** saved filters reject unknown criteria keys, but plain `GET /tasks` still ignores them. Making `GET /tasks` strict could break existing clients, so I left it alone.
- **Tests that passed without new code:** the slice 4 test passed the first time it ran. To check it can fail, I ran it against two deliberate bugs, one hiding archived tasks and one freezing results the first time a filter is applied. It failed both times, and I restored the code. Two smaller cases (a blank name, criteria that aren't an object) also passed straight away, because the slice 1 code already rejected them.
- **Left out:** `GET /saved-filters` is in the ADR's first slice but not in your request, so I didn't build it.
- **Sample requests:** I added a save-and-apply example to `fixtures/sample-requests.http`, as `AGENTS.md` asks.
- **`AGENTS.md` commands:** it still tells agents to run `npm run lint` and `npm run tests`, but neither script exists in `package.json`. Worth fixing in a separate commit.
- **Not mine:** the change to `.claude/settings.json` was already there when I started.

Shall I commit this on `slice`, or add `GET /saved-filters` first?

--- turn: 209 s, 39 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 3

---

## Step 2: go (same session)

**Prompt:**

```text
Go.
```

**Claude:**

I committed the saved-filters work on `slice` as `b307daa add saved filters endpoint`, with all 38 tests passing. I took "Go" to mean commit, so `GET /saved-filters` is still unbuilt.

I left out `.claude/settings.json`. It was already changed before I started and isn't part of this work, so it's still uncommitted in your working tree.

Nothing has been pushed, and `slice` isn't on the remote yet. Two things are still open: building `GET /saved-filters`, and fixing the `AGENTS.md` commands that don't exist.

--- turn: 10 s, 2 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---

## Step 2: go (same session)

**Prompt:**

```text
Go.
```

**Claude:**

Next open item: `GET /saved-filters`, built test-first. Red first:
Red: the route is missing (`404`). Now the code:
Green. Committing, then the `AGENTS.md` command fix as its own commit.
I added `GET /saved-filters` and fixed the commands in `AGENTS.md`. Both are committed on `slice`, and `npm run check` passes with 39 tests.

- **`800535a add GET /saved-filters`:** it returns every saved filter in the workspace with its criteria. I wrote the test first and saw it fail with `404`, then added the route. This finishes the first slice ADR 0003 describes: saving filters, listing them, and applying one with `GET /tasks?filter=<id>`. I also added the request to `fixtures/sample-requests.http`.
- **`ecd84e7 point AGENTS.md at scripts that exist`:** I replaced `npm run lint` and `npm run tests`, which don't exist, with `npm run check`. That script runs typecheck, the repository rules and the tests. I removed the lint line rather than adding ESLint, because `AGENTS.md` says a new dev dependency needs discussing first. Tell me if you want ESLint added.

Nothing is pushed, and `slice` isn't on the remote yet. `.claude/settings.json` still has its earlier change, uncommitted.

The ADR's follow-ups are still unbuilt:
- what wins when `filter` is sent together with `status` or `projectId` (still `400`);
- a condition to hide archived tasks;
- a priority condition;
- a "not done" condition;
- date conditions.

Next step is to push `slice` and open a PR. Shall I?

--- turn: 52 s, 14 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---

## Step 3: commit the slice (same session)

**Prompt:**

```text
Commit this slice with a conventional commit message.
```

**Claude:**

The slice is already committed, but as three commits whose messages don't follow the conventional format the repo uses (`docs:`, `chore:`). None of them are pushed. I'll fold the two feature commits into one `feat:` commit and turn the `AGENTS.md` fix into a separate `docs:` commit, since `AGENTS.md` asks for one concern per commit.
I rewrote the slice's history with conventional commit messages. The code is unchanged and `npm run check` still passes with 39 tests.

- `bc86acc feat(saved-filters): save criteria and apply them with GET /tasks?filter=<id>` holds the whole feature in one commit.
- `8de516e docs(agents): point checks at scripts that exist` holds the `AGENTS.md` fix separately, since it's a different concern.

I compared the new history with the old one, and the only difference is your uncommitted `.claude/settings.json` change, which I left out. Nothing had been pushed, so rewriting history affected nothing remote. If you want the old three commits back, run `git reset --hard ecd84e7`. Note that `--hard` would also throw away the `.claude/settings.json` change unless you save it first.

Nothing is pushed yet, and `slice` still isn't on the remote.

--- turn: 28 s, 3 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---
