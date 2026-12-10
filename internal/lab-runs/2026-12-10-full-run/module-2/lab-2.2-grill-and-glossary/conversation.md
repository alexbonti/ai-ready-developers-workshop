# Lab 2.2 · Grill and glossary: the conversation

Every prompt (typed by the attendee, or a scripted answer) and what Claude said back, in order.
Tool calls are left out; the step pages and transcripts have them.

## Step 2: grill

**Prompt:**

```text
/grill-me briefs/brief-2.md
```

*Skills loaded: grilling*

**Claude:**

I've read the brief and the code. Before the questions, here is what the code shows, because it settles some of the brief's questions on its own:

- **There are no users or logins.** Nothing identifies who sent a request, so filters can't be personal unless we build user identity first.
- **`GET /tasks` only filters by `projectId` and exact `status`.** It has no priority filter, no "not done", no archived flag, no relative dates, and no lookup by project name. So none of your three example filters works today, not even "everything in Support", which would need the project's id.
- **"Tasks I meant to finish" doesn't match any field.** Tasks have no assignee, and the only timestamp is `updatedAt`. There is no "completed at" or "due last week" query.
- **Projects can't be deleted.** There is no delete route, so the deleted-project question has nothing to act on yet.
- **Records are kept in memory** (ADR 0001). A saved filter is data people write, not something we can work out from the task list, so it needs its own storage.

Round 1 is below. Each question can be answered now, without waiting on the others.

---

❓ **Q1** - **Shared across the workspace**: Saved filters are shared. Anyone can see, use, and reuse any filter. Making them personal waits until we have user identity, which is a separate brief.

➡️ Yes, shared. Personal filters can't work without users, and shared is what you leaned towards anyway.

---

❓ **Q2** - **A saved filter is just a saved `GET /tasks` query**: A filter stores exactly the parameters `GET /tasks` accepts, and nothing else. If you want a filter to support a new condition (priority, "not done", archived, date ranges, project by name), we add it to `GET /tasks` first. Saved filters then get it for free. So example 1 works once you use the project id, and examples 2 and 3 wait until `GET /tasks` can express them.

➡️ Yes. This keeps one filtering engine and avoids a second query language. Examples 2 and 3 become their own tickets against `GET /tasks`.

---

❓ **Q3** - **Own storage, in a third in-memory Map**: Saved filters get their own `Map` in `src/store/memory.ts`, with store methods next to the existing ones. They're lost on restart, the same as projects and tasks, per ADR 0001.

➡️ Yes.

---

❓ **Q4** - **Both an id and a unique name, like projects**: Each filter gets an id like `flt_…`, which never changes, and a name. Names must be unique: a duplicate gets `409 conflict`, the same as `POST /projects`. Names are trimmed and limited to 120 characters.

➡️ Yes. Use the id in URLs and links, and show the name to people. Rejecting duplicate names avoids two "Support" filters that look the same.

---

❓ **Q5** - **Apply a filter with its own endpoint, not a new `GET /tasks` parameter**: A client runs a filter with `GET /saved-filters/:id/tasks`. Adding `?filter=<id>` to `GET /tasks` would mean deciding what happens when a saved filter and explicit parameters conflict, and it would change the most-used endpoint.

➡️ Yes, a separate endpoint. A `?filter=` parameter can come later if clients want to narrow a saved filter further.

---

❓ **Q6** - **No separate sharing feature**: Every filter is already shared (Q1), so "sending a teammate a link" just means sending `/saved-filters/:id/tasks`. We don't need invites, permissions, or share tokens.

➡️ Yes.

---

❓ **Q7** - **Missing projects: check when saving, return an empty list when running**: Saving a filter whose `projectId` doesn't exist returns `400`, the same as `POST /tasks`. If a project somehow goes missing later, running the filter returns `[]`, which is what `GET /tasks?projectId=<unknown>` returns today. We decide anything more when a project-delete route exists.

➡️ Yes. No delete route exists, so this is enough for now.

---

❓ **Q8** - **Record it in the glossary and an ADR**: Add a "Saved filter" entry to `GLOSSARY.md`. Add ADR 0003 covering the new public type and the extra store methods; AGENTS.md requires an ADR when a public type changes.

➡️ Yes.

---

Once these are settled, round 2 will choose the slice. My current proposal is `POST /saved-filters`, `GET /saved-filters` and `GET /saved-filters/:id/tasks`, supporting `projectId` and `status` only, with editing and deleting filters left out. Round 2 will also decide the response shapes and test cases.

The handbook's Public API page is the matching one. I'm following its "evolve by adding" rule: this design only adds endpoints and doesn't change `GET /tasks`.

--- turn: 57 s, 8 turns
--- skills loaded: grilling · subagent tool calls: 0 · hook messages: 3

---

## Step 2: product owner answers, round 2 (scripted) (same session)

**Prompt:**

```text
Yes to every recommended answer, except two: a saved filter is applied with GET /tasks?filter=<id>; and what wins when the request also sends status or projectId, leave it open, we'll prototype it. Next round.
```

**Claude:**

Noted: filters are applied with `GET /tasks?filter=<id>`, and which side wins when a request also sends `status` or `projectId` stays open until the prototype. Q1–Q4 and Q6–Q8 are settled as recommended.

Round 2 is below. Each question can be answered now, without waiting on the others.

---

❓ **Q9** - **Reject the conflict case until the prototype decides it**: The slice still needs some behaviour when a request sends `?filter=` together with `status` or `projectId`. Until the prototype picks a rule, the slice returns `400 bad_request` ("filter cannot be combined with status or projectId yet"). Whatever rule we choose later only starts accepting requests that are rejected today, so it won't break any client.

➡️ Yes. Rejecting now keeps every option open. Picking a winner now would lock clients into a rule before the prototype has decided it.

---

❓ **Q10** - **Run the prototype after the slice, separately**: The precedence prototype is a throwaway, built with the `prototype` skill. It compares three options side by side: the filter wins, explicit parameters win, or both apply together (AND). It runs after the slice is merged, and its result becomes its own small ticket that removes the 400.

➡️ Yes. The slice doesn't need the answer because Q9 covers it, so the prototype doesn't hold anything up.

---

❓ **Q11** - **Unknown filter id → `400 bad_request`**: `GET /tasks?filter=flt_nope` returns `400` with "unknown filter: flt_nope". That matches how `POST /tasks` reports an unknown project. It isn't a `404`, because the `/tasks` collection itself exists.

➡️ Yes.

---

❓ **Q12** - **Save the filter conditions in a nested `criteria` object**: `POST /saved-filters` takes `{ "name": "Support todo", "criteria": { "projectId": "prj_…", "status": "todo" } }` and returns `201` with `{ id, name, criteria, createdAt }`. Keeping the filter's name apart from its conditions means `criteria` can grow as `GET /tasks` grows, without clashing with names.

➡️ Yes.

---

❓ **Q13** - **Validate criteria once, with the same code `GET /tasks` uses**: Move the `GET /tasks` parameter check into one shared function. Saving a filter and running `GET /tasks` both call it, so a filter can never hold a condition `GET /tasks` would reject. This follows from Q2.

➡️ Yes.

---

❓ **Q14** - **Reject unknown keys in `criteria`**: `PATCH /tasks` silently ignores unknown keys. Saved filters shouldn't: if someone saves `{ "priority": "high" }` today, it would quietly match every task. The request returns `400` and names the unsupported key.

➡️ Yes. A filter that quietly ignores a condition gives wrong results without anyone noticing.

---

❓ **Q15** - **Require at least one condition**: Saving `criteria: {}` returns `400`. Allowing empty filters later wouldn't break anyone, but forbidding them after people have saved some would.

➡️ Yes.

---

❓ **Q16** - **Name matching works like project names**: Names are trimmed, required, at most 120 characters, and compared case-sensitively. This matches `findProjectByName`, so "Support" and "support" count as different names.

➡️ Yes, to stay consistent with projects. Say no if you want "Support" and "support" treated as the same name for both projects and filters; that would be a separate change.

---

❓ **Q17** - **Slice scope: create, list, apply**: The slice is `POST /saved-filters`, `GET /saved-filters` (in the order they were created) and `GET /tasks?filter=<id>`. Editing, deleting and fetching a single filter are left out.

➡️ Yes. These three are the least that lets someone save a filter and use it end to end.

---

Round 3 will confirm the end-to-end test list in `tests/saved-filters.test.ts`, how the work splits into commits, and the ADR 0003 outline.

--- turn: 27 s, 2 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---

## Step 2: product owner answers, round 3 (scripted) (same session)

**Prompt:**

```text
Yes to every recommended answer, except two: a saved filter is applied with GET /tasks?filter=<id>; and what wins when the request also sends status or projectId, leave it open, we'll prototype it. Next round.
```

**Claude:**

Your answers repeat the two changes from round 1, and round 2 already builds them in. Filters are applied with `GET /tasks?filter=<id>` (Q11, Q17). The conflict rule stays open: until the prototype decides it, the slice returns `400` for that case (Q9), and the prototype runs after the slice (Q10). I'm taking that as yes to Q9–Q17. If you meant the conflict case to do something other than return `400` until the prototype, say so and I'll reopen Q9.

Round 3 is below. It's the last round, because everything is decided except how the work is built.

---

❓ **Q18** - **Where the code goes**:
- `src/domain/saved-filter.ts` holds the `SavedFilter` type, the `criteria` type, the name check and the shared criteria parser from Q13. The parser lives in the domain layer so the tasks route and the saved-filters route can both import it without importing each other.
- `src/routes/saved-filters.ts` holds `savedFilterRoutes`, which is added to the route table in `src/server.ts`.
- `src/store/memory.ts` gets four methods: `listSavedFilters`, `findSavedFilter`, `findSavedFilterByName` and `createSavedFilter`. `reset()` clears the new Map too. The store keeps its own copy of `criteria`, so a caller can't change a saved filter after saving it.

➡️ Yes.

---

❓ **Q19** - **Four commits, docs first**:
1. `docs: add saved filter to glossary and ADR 0003`
2. `refactor: move GET /tasks query parsing into a shared criteria parser`. Behaviour doesn't change, and the existing `tests/tasks.test.ts` must pass untouched.
3. `add saved filters create and list endpoints` (store, domain, routes, tests)
4. `apply saved filters with GET /tasks?filter=<id>` (tests included)

Each commit is built test-first with the `tdd` skill: a failing test, then the code to pass it.

➡️ Yes. Commit 2 on its own shows reviewers that the parser move changed nothing.

---

❓ **Q20** - **End-to-end tests in `tests/saved-filters.test.ts`**:

Create:
- valid filter → `201` with `{ id: /^flt_/, name, criteria, createdAt }`
- duplicate name → `409 conflict`
- name missing, blank, or longer than 120 characters → `400`
- `criteria` missing, not an object, or `{}` → `400`
- unknown key such as `priority` → `400` naming the key
- bad `status` → `400` with the same message `GET /tasks` uses
- `projectId` that doesn't exist → `400`

List:
- an empty store returns `[]`
- filters come back in the order they were created

Apply:
- `?filter=<id>` returns the same tasks as the equivalent `GET /tasks?projectId=…&status=…`
- unknown id → `400`
- empty `?filter=` → `400`
- `?filter=` together with `status` → `400`; together with `projectId` → `400`

➡️ Yes. The "same tasks as the equivalent query" test is the important one, because it pins down that a saved filter is only a saved query (Q2).

---

❓ **Q21** - **What ADR 0003 covers**: Title "Saved filters are stored `GET /tasks` queries". It records:
- filters are shared, because there are no users yet
- each filter has an id and a unique name
- `criteria` can only hold conditions `GET /tasks` accepts, and unknown keys are rejected
- filters are applied through `?filter=`, and combining that with explicit parameters returns `400` until the prototype ADR settles it
- filters are kept in memory under ADR 0001

It lists the follow-ups too: the conflict rule, personal filters once users exist, editing and deleting filters, what happens when a project is deleted, and adding priority, "not done" and date conditions to `GET /tasks`.

➡️ Yes.

---

If you say yes to all four, the frontier is empty and every branch has been covered. I'll wait for your confirmation before building anything.

I also found two problems outside this brief and left both alone:
- `POST /tasks/:id/archive` is defined twice, in `src/routes/tasks.ts` and in `src/routes/archive.ts`. The router uses whichever is registered first.
- AGENTS.md tells agents to run `npm run tests`, but the test command it lists is `npm test`.

--- turn: 21 s, 1 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---

## Step 2: product owner answers, round 4 (scripted) (same session)

**Prompt:**

```text
Yes to every recommended answer, except two: a saved filter is applied with GET /tasks?filter=<id>; and what wins when the request also sends status or projectId, leave it open, we'll prototype it. Next round.
```

**Claude:**

There isn't another round: every decision is made. Your two changes are already in the design. Filters are applied with `GET /tasks?filter=<id>`. Until the prototype picks a rule, sending `filter` with `status` or `projectId` returns `400`, which leaves every option open. Your last three replies were word for word the same, so I'm reading this one as yes to Q18–Q21.

Here is the whole design. Please confirm it's right before I build anything.

**Design**
- **Scope:** filters are shared across the workspace. There are no users yet, so filters can't be personal.
- **What a filter holds:** a saved filter is just a saved `GET /tasks` query. Its `criteria` can only hold `projectId` and `status`. Unknown keys and empty `criteria` are rejected. Both saving a filter and `GET /tasks` check criteria with the same shared parser.
- **Storage:** filters live in a third in-memory Map, per ADR 0001.
- **Identity:** each filter has a `flt_…` id and a name. Names must be unique (`409` on a duplicate), are compared case-sensitively, and are limited to 120 characters.
- **Applying a filter:** `GET /tasks?filter=<id>`.
  - An unknown or empty id returns `400`.
  - Sending `filter` with `status` or `projectId` returns `400` until the prototype decides.
- **Sharing:** there's no sharing feature. To share a filter, send the `?filter=<id>` URL.
- **Missing projects:** saving a filter with a `projectId` that doesn't exist returns `400`. Running a filter whose project has gone returns `[]`.

**Slice:** `POST /saved-filters`, `GET /saved-filters` and `GET /tasks?filter=<id>`. Editing, deleting and fetching a single filter are left out.

**Build plan:** four commits.
1. Glossary entry and ADR 0003
2. Move the criteria parser, with no change in behaviour
3. Create and list endpoints
4. `?filter=` on `GET /tasks`

Each commit is built test-first and covered by the test list in Q20.

**After the slice:**
- a prototype for which side wins when `filter` is sent with `status` or `projectId`
- new conditions on `GET /tasks`: priority, "not done", and dates, for your examples 2 and 3
- personal filters once users exist
- editing and deleting filters
- what happens to filters when a project is deleted

Two problems outside this brief are still open: `POST /tasks/:id/archive` is defined twice, and AGENTS.md says `npm run tests` where it means `npm test`.

Do we agree on the design? If yes, I'll create a branch off `slice` and start with commit 1.

--- turn: 11 s, 1 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---

## Step 2: the scripted closing reply (same session)

**Prompt:**

```text
Yes, we share an understanding. Don't write any code; the glossary and ADR are fine.
```

*Skills loaded: domain-modeling*

**Claude:**

I've added the "Saved filter" entry to the glossary and written ADR 0003. I didn't write any code, and nothing is committed; both files are uncommitted changes on `slice`.

- **`GLOSSARY.md`**: a new "Saved filter" entry, written in the same style as the existing entries. It says a saved filter is a named, reusable task-list query that belongs to the whole workspace and can only hold conditions the task list already accepts. It names those conditions "criteria" and lists "view", "saved search" and "smart list" as terms to avoid. I left out ids, storage and status codes, because the glossary should define terms, not implementation.
- **`docs/adr/0003-saved-filters-are-stored-task-queries.md`**: uses the same sections as ADRs 0001 and 0002. It records every decision we agreed, including `GET /tasks?filter=<id>` and the `400` that stands until the prototype settles which side wins. It also gives the reasons for rejecting a separate endpoint and a separate filter language, and lists the follow-up work.

Two details need checking:
- I set **Owners: platform** because the two earlier ADRs use it, but nobody told me who owns this decision. Please correct it if it's someone else.
- I marked the ADR **accepted** because you agreed the design. The conflict rule inside it is explicitly still open.

When you want to commit, this matches commit 1 of the plan: `docs: add saved filter to glossary and ADR 0003`.

--- turn: 29 s, 6 turns
--- skills loaded: domain-modeling · subagent tool calls: 0 · hook messages: 2

---

## Step 3: pin the words (same session)

**Prompt:**

```text
/grill-with-docs
```

*Skills loaded: grilling, domain-modeling*

**Claude:**

I'm treating this session as grilling the saved-filter design we just wrote down, this time focusing on its wording. I compared `GLOSSARY.md` and ADR 0003 against the code, and found four places where the words are loose.

1. **Archived tasks.** The glossary says archiving moves a task "out of the active board", and `src/routes/archive.ts` calls that "the day-to-day task list". But `store.listTasks` only checks `projectId` and `status`, so `GET /tasks` returns archived tasks too. Because a saved filter is a stored `GET /tasks` query, saved filters will return archived tasks as well.
2. **"Filter" means two things.** The code comment in `tasks.ts` says "Query filters", and the store type is `TaskFilter`. Both refer to plain conditions. But `?filter=<id>` refers to a saved filter. "Filter" now names both the conditions and the saved, named thing.
3. **"Workspace" is never defined.** My glossary entry uses it, and so does `src/routes/projects.ts` ("project names stay unique within a workspace"), but the glossary has no entry for it.
4. **"Not done" and "last week" are loose.** The glossary itself warns that "archived" sometimes means "done", and the brief's examples use both ideas loosely.

Round 1:

---

❓ **Q1** - **Saved filters include archived tasks, as `GET /tasks` does today**: A saved filter returns exactly what its query returns, so archived tasks are included. Hiding archived tasks would be a new condition added to `GET /tasks` first, such as an archived yes/no option, under the "evolve by adding" rule. The glossary entry would say a saved filter shows archived tasks unless its criteria say otherwise.

The alternative is to hide archived tasks from saved filters by default. That would break the "a saved filter is only a saved query" rule and the test that checks a filter returns the same tasks as the equivalent query.

➡️ Yes, include them. Add "hide archived tasks" to the ADR's follow-up list.

---

❓ **Q2** - **The conditions are called "criteria"; "filter" on its own means a saved filter**: Add a glossary entry for **Criteria**: the conditions that choose which tasks to list, such as project and status. Its "avoid" list would include "filter" and "query params". The **Saved filter** entry then says a saved filter is criteria stored under a name. In the API, `?filter=<id>` keeps your chosen name and always refers to a saved filter.

➡️ Yes. This keeps your `?filter=` choice and removes the double meaning from the glossary.

---

❓ **Q3** - **Define "Workspace"**: Add **Workspace**: the shared space every project, task and saved filter belongs to. Project names and saved-filter names are unique within it. Today each running server has exactly one workspace. The glossary has no word for "one server" and shouldn't, so the definition leaves that out.

➡️ Yes.

---

❓ **Q4** - **"Not done" means status `todo` or `doing`, whether or not the task is archived**: When the ADR's follow-up says a "not done" condition, it means `status ≠ done`, and archiving doesn't affect it. A task can be archived and still not done, for example when the overdue sweep archives a `todo` task. That is the trap the glossary warns about.

➡️ Yes. Write it into the ADR follow-up so the future ticket can't read "not done" as "not archived".

---

❓ **Q5** - **"The tasks I meant to finish last week" means "due last week and not done"**: Record the brief's third example as "due date in the previous calendar week, status not `done`". Drop the "I", because there are no users or assignees. Calendar weeks follow ADR 0002's local-day rule. Which day a week starts on is left for that follow-up ticket.

➡️ Yes. It's the only reading the current model supports. Whether it should include archived tasks follows Q1 and Q4.

---

❓ **Q6** - **A saved filter runs fresh each time it's used**: A saved filter stores its criteria, not its results, and works out its tasks again each time it's applied. Once date conditions exist, a "last week" filter means last week as of when you run it, not as of when you saved it. Add this to the glossary entry and the ADR, because it shapes how date criteria must be stored later.

➡️ Yes. The alternative would freeze dates at save time, and no one would want that from a reusable filter.

---

Round 2 depends on Q2. It will decide whether commit 2 also renames the store's `TaskFilter` type to `TaskCriteria`, so the code uses the glossary's word.

--- turn: 43 s, 5 turns
--- skills loaded: grilling, domain-modeling · subagent tool calls: 0 · hook messages: 2

---

## Step 3: answer the terms round (scripted) (same session)

**Prompt:**

```text
Yes to every recommended answer, and yes, write the docs.
```

**Claude:**

The docs are updated:

- **`GLOSSARY.md`** has new **Workspace** and **Criteria** entries. The **Saved filter** entry now says a saved filter is criteria kept under a name, that it works out its tasks again each time it's used, and that archived tasks appear unless its criteria exclude them.
- **ADR 0003** has two new decisions:
  - a saved filter stores criteria, and relative dates are worked out when it runs;
  - its results match the equivalent `GET /tasks` query, archived tasks included.

  The follow-up list now spells out the "hide archived" condition. It defines "not done" as status `todo` or `doing`, whether or not the task is archived. It records "last week" as "due in the previous calendar week and not `done`".

That edit showed one more mismatch. Round 2:

---

❓ **Q7** - **Rename `TaskFilter` to `TaskCriteria` in commit 2**: In `src/store/memory.ts`, the store's `TaskFilter` type becomes `TaskCriteria`. In `src/routes/tasks.ts`, the comment "Query filters" becomes "Criteria". Commit 2 already moves this parsing code without changing behaviour, so renaming there makes no separate change. Afterwards the code and the glossary use the same word.

➡️ Yes.

---

❓ **Q8** - **Change the Archive entry: archived tasks still appear in task lists**: The **Archive** entry says archiving moves a task "out of the active board", but the glossary never defines "board". The API still lists archived tasks, which we just made official for saved filters. The proposed wording:

> Marking a task as no longer part of active work, without deleting it. Archiving sets `archivedAt`; an archived task stays readable and still appears when tasks are listed, unless criteria exclude it.

The paragraph saying "archived" versus "done" stays. Its "left the board" becomes "left active work".

➡️ Yes. Otherwise the glossary contradicts both the code and ADR 0003.

---

❓ **Q9** - **Fix the `src/routes/archive.ts` comment in commit 2**: The comment says archiving removes a task "from the day-to-day task list", which isn't true, because `GET /tasks` still returns it. Change the comment to match the Q8 wording, in the same commit as Q7. It's a code file, so I'll only change it when the build starts, not now.

➡️ Yes.

---

If you say yes to all three, every branch has been covered: I'll make the Q8 glossary edit now and add Q7 and Q9 to the commit 2 plan.

--- turn: 31 s, 6 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---

## Step 3: answer the terms round (scripted) (same session)

**Prompt:**

```text
Yes to every recommended answer, and yes, write the docs.
```

**Claude:**

I've rewritten the **Archive** entry in `GLOSSARY.md` with the Q8 wording. An archived task now marks work that "left active work" rather than "left the board", and the entry says archived tasks still appear in task lists unless criteria exclude them. I left out the undefined word "board".

Every branch is now covered. Compared with before this session:

- **The glossary has the right words.** "Criteria" means the conditions that pick tasks. "Filter" on its own means a saved filter. Workspace is defined. Archive no longer suggests archived tasks drop out of task lists.
- **ADR 0003 now says:**
  - a saved filter stores criteria and works out its tasks each time it runs;
  - its results include archived tasks, the same as `GET /tasks`;
  - "not done" means status `todo` or `doing`, whether or not the task is archived;
  - "last week" means due in the previous calendar week and not `done`.
- **Commit 2 has two more changes, which I'll make when the build starts:**
  - rename the store's `TaskFilter` type to `TaskCriteria`, and the "Query filters" comment to "Criteria";
  - correct the `src/routes/archive.ts` comment that wrongly says archived tasks leave the task list.

I haven't written any code, and nothing is committed: `GLOSSARY.md` and the new ADR are uncommitted changes on `slice`.

Do you agree this is the whole picture? If so, the next step whenever you want it is commit 1, `docs: add saved filter to glossary and ADR 0003`.

--- turn: 11 s, 2 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---
