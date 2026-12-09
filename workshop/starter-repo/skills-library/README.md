# Skills library

Skills you can copy into this repo. Nothing here loads until you copy it: Claude Code only loads
skills from `.claude/skills/<name>/SKILL.md` (restart `claude` after adding a new folder).

```bash
cp -r skills-library/mattpocock/tdd .claude/skills/
```

| Folder | Skills | Source | License |
|---|---|---|---|
| `mattpocock/` | grill-me, grilling, grill-with-docs, domain-modeling, prototype, tdd, pr, diagnosing-bugs | Matt Pocock's skills, v1.3.1 | MIT, see `mattpocock/LICENSE` |
| `pstack/` | create-verification-skill, prove-it-works | pstack by Lauren Tan (cursor/plugins@cdc384e) | MIT, see `pstack/LICENSE` |

Some skills call others. `grill-me` calls `grilling`, and `grill-with-docs` calls `grilling` and
`domain-modeling`, so copy those too.

Changes from the originals: the Codex `agents/` metadata folders are left out;
`create-verification-skill` writes to `.claude/skills/` instead of `.cursor/skills/`; and
`prove-it-works` is a new skill built on pstack's `principle-prove-it-works`, adding the
`proof/report.html` page.
