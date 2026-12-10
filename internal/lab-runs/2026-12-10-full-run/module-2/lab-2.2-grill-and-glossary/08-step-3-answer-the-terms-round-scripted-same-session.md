# Step 3: answer the terms round (scripted) (same session)

Step 047 of the run · Claude prompt · exit 0

## Prompt

```text
Yes to every recommended answer, and yes, write the docs.
```

## What Claude did and said

```text
[HOOK EVENT] hook_started {"type":"system","subtype":"hook_started","hook_id":"ea19ccf1-b0d8-4954-860d-cc3817e9589c","hook_name":"SessionStart:resume","hook_event":"SessionStart","uuid":
[HOOK EVENT] hook_response {"type":"system","subtype":"hook_response","hook_id":"ea19ccf1-b0d8-4954-860d-cc3817e9589c","hook_name":"SessionStart:resume","hook_event":"SessionStart","outpu
[tool] Read {"file_path":"<scratch>
[tool] Read {"file_path":"<scratch>
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
[tool] Edit {"replace_all":false,"file_path":"<home>\\AppData\\Local\\Temp\\claude\\s\\470042222178\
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
```

Full transcript (stream-json): `transcripts/047.jsonl.gz`
