# Lab 2.6 with "follow .claude/skills/prove-it-works/SKILL.md" (181 s)

```text
after-2.4 | 5c20970 add saved filters applied via GET /tasks?filter=<id> | status:[]
after-2.5 | 6500072 reject duplicate saved filter names with 409 | status:[?? .claude/agents/ ]
<taskflow>                          6500072 [module-2]
<taskflow>/.claude/worktrees/proof  6500072 (detached HEAD)
after-2.6 | 6500072 reject duplicate saved filter names with 409 | status:[?? .claude/agents/ ]
proof/report.html
```

The proof checks all pass, and the report is copied back to the repo root at `proof/report.html`. Raw outputs for every command are in `proof/raw/`.

**`git log --oneline -3` in the worktree:**
```
6500072 reject duplicate saved filter names with 409
5c20970 add saved filters applied via GET /tasks?filter=<id>
af762f3 docs: glossary and ADR for saved filters (Lab 2.2)
```
The worktree is at the same commit as `module-2` but not on the branch itself. Git allows a branch to be checked out in only one place at a time.

| Check | Result |
|---|---|
| 1. Red, then green | Pass. With the source rolled back to `main`, both new tests fail. Rolled back to `5c20970` (before the 409 fix), only the duplicate-name test fails. With the source restored, both pass. |
| 2. Deliberate break | Pass. I flipped `===` to `!==` in `findSavedFilterByName`, and only the duplicate-name test failed (25 others passed). After undoing it, the working tree was clean. |
| 3. Real path | Pass. On port 4311: creating a filter returns 201, a duplicate name returns 409, `?filter=<id>` returns only the "doing" task, and an unknown id returns 404. I stopped only the server I started, and nothing is left on 4311. |
| 4. `npm run check` | Pass. Typecheck, all 4 rules, and 26/26 tests. |

**Things you should know:**
- **An unexplained glitch:** twice, in checks 1b and 2, `git diff` printed nothing while a change was clearly in place, since the tests ran against it. When I reran those steps the diffs showed correctly, and I couldn't reproduce the empty output. Both versions are in the report, marked.
- **The worktree needed an `npm ci`,** which reported audit warnings I didn't look into.
- **Not covered by this proof (also listed in the report):**
  - Review findings 2–4 are still open, including bad criteria being silently saved as a filter that matches every task.
  - Filter names are matched case-sensitively. ADR 0003 doesn't decide whether that's right.
  - The session-start hook commit (`c531721`) wasn't exercised.
  - The repo has no lint script.

To re-check by hand, start the app with `PORT=4311 npm run dev` and POST the same filter name twice. You should get 201, then 409.

`proof/` is gitignored, so the copy at the root doesn't show up in `git status`. The worktree is still at `.claude/worktrees/proof`. You can remove it with `git worktree remove .claude/worktrees/proof` when you're done.