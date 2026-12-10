# Lab 2.8: `/pr`, then the five-rule check prompt (2026-12-11, Claude Code 2.1.341)

Headless, a new session per run, `/pr` then `-c` with the slide's step 2 prompt. Run 1 on the clone
from `../2026-12-11-lab-2.8-pr/` (after Lab 2.6, old "npm test" slice), run 2 on the clone from
`../2026-12-11-lab-2.4-npm-run-check/` (after Lab 2.5).

| | Run 1 | Run 2 |
|---|---|---|
| `/pr` | 39 s | 51 s |
| Check prompt | 32 s | 30 s |
| Rules found missing | Why; one topic (probe commit) | Why; one topic; what could break and safe to undo incomplete |
| Asked for the why? | No: took it from `briefs/brief-2.md` | No: took it from `briefs/brief-2.md`, and noted the slice covers 1 of its 3 examples |
| Invented anything? | No | No (its 404 claim matches that clone's code) |
| Offered to rewrite history | Yes: move the probe commit off `module-2` | Yes: rebase it out |
