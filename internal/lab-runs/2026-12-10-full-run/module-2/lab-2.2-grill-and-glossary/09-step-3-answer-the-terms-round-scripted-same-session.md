# Step 3: answer the terms round (scripted) (same session)

Step 048 of the run · Claude prompt · exit 0

## Prompt

```text
Yes to every recommended answer, and yes, write the docs.
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"86cd3845-bc2c-4db3-bd45-55547ccb7789","hook_name":"SessionStart:resume","hook_event":"SessionStart","uuid":
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"86cd3845-bc2c-4db3-bd45-55547ccb7789","hook_name":"SessionStart:resume","hook_event":"SessionStart","outpu
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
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
```

Full transcript (stream-json): `transcripts/048.jsonl.gz`
