# Step 4: commit the docs (only GLOSSARY.md and docs/ changed?)

Step 049 of the run · shell command · exit 0

## Command

```bash
git status --short; git add GLOSSARY.md docs && git -c user.name=attendee -c user.email=attendee@example.invalid commit -q -m 'docs: glossary and ADR for saved filters' && git log --oneline -3; grep -n -i 'saved filter' GLOSSARY.md | head -3; ls docs/adr; grep -n -iE 'shared|team|user|filter=' docs/adr/0003* | head -8
```

## Output

```text
 M GLOSSARY.md
?? docs/adr/0003-saved-filters-are-stored-task-queries.md
9c30c92 docs: glossary and ADR for saved filters
2985e41 chore: probe the repo at session start
5a18f5d chore: add skills for Module 2
30:The shared space that every project, task and saved filter belongs to.
31:Project names and saved filter names are unique within a workspace.
37:"query params" for this idea: "filter" on its own means a saved filter.
0001-in-memory-store.md
0002-dates-are-calendar-days.md
0003-saved-filters-are-stored-task-queries.md
9:Teams keep typing the same filters into `GET /tasks` and want to save them
10:under a name. `taskflow` has no users or authentication, so nothing identifies
17:- A saved filter is shared by the whole workspace. Personal filters wait for
18:  user identity.
34:- Clients apply a saved filter with `GET /tasks?filter=<id>`. An unknown or
43:  `?filter=<id>` URL.
57:  `GET /tasks?filter=<id>`. Editing, deleting and fetching one filter come
68:    There is no "I" until users or assignees exist. Weeks follow ADR 0002's
```
