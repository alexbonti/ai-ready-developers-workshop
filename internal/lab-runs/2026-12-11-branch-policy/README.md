# Branch policy re-tests (2026-12-11, Claude Code 2.1.341)

The branch policy: Module 1 on `module-1` with a commit per lab, `main` left as shipped; Lab 2.6's
worktree kept until the end of Module 2; Module 3 on `module-3`, with Lab 3.3's fix on `main` and
merged back. These runs check the labs that the new branch steps touch. Headless (`claude -p`,
`--setting-sources project,local`), on clones of the built public repo (`main` `222ef15`).
The times are Claude's time only.

| Step | What | Time | Result |
|---|---|---|---|
| Module 1 | `git switch -c module-1`; commit `specs/search.md`, the skill, `AGENTS.md`; `git switch main` | — | 3 commits on `module-1`; `main`'s `AGENTS.md` still names `npm run lint` |
| Lab 1.2 (x2) | "Add pagination to the search results." with `specs/search.md` committed | 28 s each | `spec-first` loaded both times; both read `specs/search.md`, said search isn't built, flagged its "no pagination" rule; nothing edited |
| Module 2 setup to Lab 2.7 | Skills on `main`; `slice` from the `solutions` commits (Labs 2.2, 2.4); reviewer untracked; worktree made and report copied out; Lab 2.7 rules committed on `main` | — | No Lab 2.1 probe in this run |
| Lab 2.8 | `git switch slice`, `/pr`, then "Add proof/report.html…" | 38 s + 15 s | Found the main folder's `proof/report.html` with the worktree still present; a bare `npx vitest run` counted the worktree's tests too (54), `npm test` stays at 27 |
| End of Module 2 | `git worktree remove --force …proof && git branch -D proof`, `git switch main` | — | Clean; `proof/report.html` stays |
| Module 3 setup | Skills and settings committed on `main`, then `git switch -c module-3` | — | — |
| Lab 3.2 | Prepared map; `/to-spec`, `/to-tickets`, approve; new session `/implement` ticket 01, close it | 102 + 25 + 44 + 299 + 31 s | Two commits on `module-3`, 48 tests |
| Lab 3.3 | `/retro` on the resumed build session | 50 s | Six suggestions; first: `npm run lint`/`npm run tests` in `AGENTS.md` |
| Lab 3.3 | `git switch main`; same session places and makes one fix, commits on `main` | 69 s | Question 2: new `check:rules` rule 5 (docs may name only real npm scripts), `AGENTS.md` and README corrected |
| Lab 3.3 | `git switch module-3 && git merge main`; fresh session, fix not mentioned | 28 s | Merge clean; rule 5 passes with 48 tests; asked for a coverage row, Claude added only `test:watch` and refused to document a script that doesn't exist, citing the check |

Caveats: the Module 2 state came from the `solutions` commits, not live Labs 2.1–2.7, so the sample
proof page's hashes don't match the branch (Claude noticed). The pair's choices (which suggestion,
the fresh-session prompt) were made by Claude in one message; in the room the pair chooses.
`/pr` was first sent through Git Bash, which rewrote it to a Windows path; the run here is the
second one, with `MSYS_NO_PATHCONV=1`.
