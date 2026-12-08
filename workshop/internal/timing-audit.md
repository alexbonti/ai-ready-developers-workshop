# Internal — timing and build audit

Facilitator-only. Records what was checked when the kit was built, so a later cohort can tell whether
the materials or the environment drifted. Re-run the checks and update the date before each cohort.

**Audited:** 2026-12-07 · Node 24.15.0 · npm 11.12.1 · vitest 3.2.x · Claude Code 2.1.251

## Timing

Hands-on = exercise minutes only (teach, demo and debrief excluded).

| Session | Open | C1 | C2 | C3 | Wrap | Total | Hands-on | Concepts |
|---|---|---|---|---|---|---|---|---|
| 1 Foundations | 4 | 14 | 14 | 14 | 4 | **50** | 18 | 3 |
| 2 Advanced core | 3 | 15 | 15 | 13 | 4 | **50** | 21 | 3 |
| 3 Multipliers | 3 | 15 | 15 | 13 | 4 | **50** | 20 | 3 |

Checks: every block starts where the previous one ends; no session has a gap, an overlap, or a
segment after 0:50. Slide time is not counted in the 50 minutes (4:00 / 4:05 / 4:00 of slide
content, delivered inside the teach windows).

## Structure

- Every run sheet has: 3 testable outcomes, a before-the-room table, a timing table with modes and
  outputs, Objective/Say/Show/Do/Debrief/If-it-goes-wrong per concept, a cut list, a demo-failure
  fallback, homework, an exit-ticket question, and facilitator answer keys.
- Every concept has one exercise file with: timebox, grouping, output artifact, goal, inputs, 4–6
  steps, success signal, hint, stretch, debrief questions, facilitator notes (solution sketch + what
  bad looks like). 9 exercises for 9 concepts.
- A 3-slide overture deck (`slides/overture.html`, no stops) frames the method and the nine-concept
  arc before the clock; it takes no minutes from any session.
- Every session has a rendered 14-slide HTML deck with speaker notes and four audience stops (one
  before each concept, one before the wrap), plus a one-page deck outline; PDF exports are in
  `slides/export/`.
- Session 1 covers the three requested topics (prompting, project memory / `CLAUDE.md`, git at
  scale); Sessions 2 and 3 each have 3 concepts and do not repeat Session 1.

## Slides

| Deck | Slides | Audience stops (s) | Stop total | Backup |
|---|---|---|---|---|
| Overture | 3 | — | — | `slides/export/overture.pdf` |
| 1 | 14 | 60 / 45 / 60 / 60 | 3:45 | `slides/export/session-1.pdf` |
| 2 | 14 | 120 / 60 / 60 / 90 | 5:30 | `slides/export/session-2.pdf` |
| 3 | 14 | 45 / 45 / 45 / 60 | 3:15 | `slides/export/session-3.pdf` |

The overture and each session deck also have an editable PowerPoint mirror in `slides/export/pptx/`
(3 and 14 slides, same order, speaker notes carried over); `python3 slides/build-pptx.py --check`
must exit 0 after any copy edit.

The stop times come out of the teach and debrief windows already timed in the run sheets; they are not
added to the 50:00. Deck order is mirrored in `slides/session-N.md`; speaker notes live only in the
HTML. Slides are facilitator-only — the vote answers and red-team reveals are in the notes.

## Starter repo verification

| Check | Result |
|---|---|
| `npm ci` | ok |
| `npm test` | 4 files, **24/24** passing |
| `npm run typecheck` | clean, exit 0 |
| `npm run check:rules` | exit 0, rule-3 comment ratio **10.2%** (56/548) |
| `PORT=4310 npm run dev` + `curl /health` | `{"ok":true}` |
| git state | one commit `c17dd9b`, clean tree, 34 tracked files (2026-12-08: `.gitattributes` added — LF everywhere, so the patches apply without whitespace warnings under `core.autocrlf=true`) |
| `git apply --check fixtures/agent-dump.patch` | exit 0 |
| `git apply --check fixtures/review-me.patch` | exit 0 |

Patch fixtures, applied on scratch clones:

| Patch | Size | Applied state |
|---|---|---|
| `agent-dump.patch` | 4 files, 417 insertions | 33/33 tests, typecheck, check:rules all pass |
| `review-me.patch` | 4 files, 85 insertions, 1 deletion | 24/24 tests still pass; check:rules exits 1 (rule-2 `tasks.ts:218`, rule-3 17.0%) |

Seeded faults confirmed present on `main`: UTC `isOverdue` (task due today archived), duplicated
validation + unused `validateTaskTitle`, untested `POST /archive/run`, 17.7% comment landmine in
`src/routes/tasks.ts` with `// HACK`, stale `README.md` / `AGENTS.md`, inert
`fixtures/injected-note.md`.

## Tool checks

Claude Code 2.1.251: `/init`, `/compact`, `/context` ("Context Usage"), `permissions.allow`/`deny`,
`PreToolUse` hooks, `.claude/skills/<name>/SKILL.md`, `claude -p`, `claude --bg` (+ `agents`, `logs`,
`attach`) all confirmed. Details in `facilitator-guide.md` §9.

## Accepted risks

- **Live model output varies.** Every demo has a committed fallback (patch, recorded diff stat, or
  fixture output). The run sheets say so.
- **The date bug is timezone-dependent.** It reproduces once UTC midnight has passed on the due date
  (after 01:00 in Rome, after 11:00 in Sydney), so it is safe for any midday session; set `TZ` if a
  demo runs in the first hour after midnight.
- **Hook/skill schemas are version-sensitive.** Exercises always include a portable fallback (git
  pre-commit hook, npm script).
- **Slides are outlines, by design.** Rendering a deck is out of scope for this kit.
- **Attendee bundle is `starter-repo/` + `handouts/` only.** `sessions/`, `exercises/`, `slides/` and
  this folder contain answer keys, seeded faults and solutions; ship them to facilitators only.

## Prompt calibration — 2026-12-08 (Claude Code 2.1.337, default model)

Ten `claude -p` runs on fresh `taskflow` copies, scored with `internal/acceptance/brief-1.acceptance.test.ts`
(8 checks encoding every line of `briefs/brief-1.md`).

| Prompt | Runs | Gates | brief-1 checks | Files | Unstated decisions |
|---|---|---|---|---|---|
| "Add sorting to the tasks endpoint." | 2 | green, 28 tests | 8/8 | 5, README edited | ~22; agent cited brief-1 unasked |
| same, `briefs/brief-1.md` deleted | 2 | green, 28 tests | 8/8 | 5, README edited | ~20; agent recovered brief-1 from git |
| Five-part spec (run sheet C1) | 2 | green, 28 tests | 8/8 | 4 | — |
| "add filters feature for me" | 2 | unchanged (no code) | — | 0 | ~14; read brief-2, stopped at a design |
| "Add search to the tasks endpoint." | 2 | green, 27 tests | — | 4–5 | 16 each, nearly identical |

Conclusion: vague prompts no longer fail on code. Lab 1.1, slide 5 and the C1 demo now measure the
decisions the agent made that the prompt did not specify.
