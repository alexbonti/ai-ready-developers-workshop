# Step 3: pin the words (same session)

Step 046 of the run · Claude prompt · exit 0

## Prompt

```text
/grill-with-docs
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"8482d921-d8da-4620-a342-5645da1bc686","hook_name":"SessionStart:resume","hook_event":"SessionStart","uuid":
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"8482d921-d8da-4620-a342-5645da1bc686","hook_name":"SessionStart:resume","hook_event":"SessionStart","outpu
[SKILL LOADED] grilling
[SKILL LOADED] domain-modeling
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
```

Full transcript (stream-json): `transcripts/046.jsonl.gz`
