# AI-Ready Developers workshop kit — agent field guide

Read this first, then only the files a task touches. Deep docs: `workshop/README.md` (program and
philosophy), `workshop/facilitator-guide.md` (running a cohort), `workshop/internal/repo-spec.md`
(authoritative starter-repo contract and seeded faults), `workshop/internal/timing-audit.md`
(verification record).

If this guide disagrees with a run sheet or a test, trust the executable source (`starter-repo` tests,
`scripts/check-rules.mjs`) and fix the guide.

## What this is

A facilitator kit for a three-session, 50-minutes-each workshop that teaches software developers to
work with AI coding agents. It contains markdown run sheets, exercise briefs, handouts, four
rendered HTML decks (a 3-slide overture plus three session decks), and one runnable starter repo
(`taskflow`) that every exercise uses. There is no build step at the kit root: the artifacts are
content plus one small npm project.

- Stack: Markdown (kit) · Node ≥22, TypeScript strict, vitest, npm, zero runtime deps (starter repo).
- Entry points: `workshop/README.md`, `workshop/sessions/*.md`, `workshop/starter-repo/package.json`.
- Primary outputs: facilitator materials + a `taskflow` repo with one clean commit and green gates.
- Not shipped to attendees: `workshop/internal/` and this file.

## Commands

The only executable artifact is the starter repo. Run everything from `workshop/starter-repo/`:

```bash
npm ci                    # install; see cache gotcha below if ~/.npm is unwritable
npm test                  # 4 files, 24 tests, all passing
npm run typecheck         # tsc --noEmit, clean
npm run check:rules       # 4 deterministic rules, comment ratio 10.2%, exit 0
npm run check             # typecheck + rules + tests = end-to-end truth for the repo
PORT=4310 npm run dev     # curl -s localhost:4310/health -> {"ok":true}
```

Patch fixtures are applied on scratch copies, never left on `main`:

```bash
git apply --check fixtures/agent-dump.patch   # 4 files, 417 insertions
git apply --check fixtures/review-me.patch    # 4 files, 85 insertions, 1 deletion
```

`review-me.patch` is intentionally red: applied, tests stay green and `check:rules` exits 1. It was
the red-team exercise in the previous flow and is kept as stretch material, not a bug.

The decks open directly from disk with no build step. After editing a deck, regenerate the PDF
backups:

```bash
cd workshop/slides && ./rebuild-pdfs.sh   # Chrome headless -> export/overture.pdf + export/session-{1,2,3}.pdf
cd workshop/slides && python3 build-pptx.py  # HTML -> export/pptx/{overture,session-1,session-2,session-3}.pptx
workshop/internal/restore-starter-repo.sh     # after cloning the kit repo: rebuild starter-repo/.git
```

## Read order by task

| Task | Read first |
|---|---|
| Change or review a session | `workshop/README.md` → `workshop/sessions/NN-*.md` → its three `exercises/` → `workshop/internal/repo-spec.md` |
| Change the starter repo or a fixture | `workshop/internal/repo-spec.md` (authoritative) → the repo's `scripts/check-rules.mjs` and `tests/` |
| Change handouts or slides | `handouts/concept-cards.md` → the matching session → `handouts/*` templates |
| Run a cohort | `workshop/facilitator-guide.md` → the session run sheet → `internal/timing-audit.md` |
| Add a concept | Session plan in `workshop/README.md` → update session, exercise, card, slide in that order |

## Architecture map

| Path | Responsibility |
|---|---|
| `workshop/sessions/` | Minute-by-minute run sheets: timing, script, demos, cut lists, answer keys |
| `workshop/exercises/` | One brief per concept: inputs, steps, success signal, hint, stretch, solutions |
| `workshop/handouts/` | Printable cards and templates used in the room (prompt, spec, PR, review, eval, retro) |
| `workshop/slides/` | Four rendered HTML decks: a 3-slide overture (no stops) plus three 14-slide sessions (4 audience stops each), shared `assets/` (CSS, JS, fonts), `index.html` landing page, outlines, PDF and PPTX exports, `build-pptx.py` |
| `workshop/starter-repo/` | Runnable `taskflow` API, tests, seeded faults, briefs, ADRs, patch fixtures |
| `workshop/internal/` | Facilitator-only: repo contract, seeded faults, answers, timing audit |
| `workshop/README.md` | Program, design rules, session summaries, sources |
| `workshop/facilitator-guide.md` | Pre-work, room setup, timing recovery, risks, assessment, tool swaps |

## Hard contracts

1. **Session shape:** exactly 3 concepts per session, 50:00 total, ≥18 minutes hands-on, a named cut
   list. Timing tables must sum to 50 and never extend past 0:50.
2. **Session scopes are fixed (flow of 2026-12-08):** Session 1 = a prompt is a spec, skills over
   prompts, context is a budget (incl. `AGENTS.md`/memory). Session 2 = measure never read, grill and
   pin the language, prove it (incl. guardrails and commit splitting). Session 3 = work bigger than
   one session, parallel and unattended, memory that compounds. No concept is taught in two sessions;
   later sessions may only point back.
3. **`workshop/internal/` never ships** and must not be referenced from attendee-facing files
   (sessions may say "facilitator-only" but not link into `internal/`). It contains the seeded faults
   and answer keys.
4. **`starter-repo` on `main` stays green:** 24 tests, clean typecheck, `check:rules` exit 0 at
   10.2% comment ratio, one commit (`chore: initial commit`), clean working tree, 34 tracked files.
5. **Fixtures apply cleanly to `main`:** `agent-dump.patch` ≥400 insertions (currently 417);
   `review-me.patch` fails rules 2 and 3 while tests stay green. Never leave either applied.
6. **Repo facts have one source:** `workshop/internal/repo-spec.md`. Every command and path cited in
   a run sheet or exercise must exist in `starter-repo/` or be clearly marked as a target file
   (e.g. `src/domain/filter.ts` *(new)*).
7. **Tool behavior is versioned:** claims about Claude Code carry "verified on 2.1.251" or a portable
   fallback. No invented flags or schemas.
8. **Language and tone:** English (US), direct, no hype, no vendor pitch.
9. **No secrets, no company code, no network at runtime.** The repo is synthetic and offline.
10. **Attendee-visible files never spoil the exercises:** no "seeded", "workshop", "exercise" or
    "facilitator" wording inside `starter-repo/` or `handouts/` — both ship in the public repo.
11. **Decks carry the interaction; the run sheet carries the clock.** The current decks are Claude
    Slides artifacts (24 / 19 / 15 slides); the HTML decks in `workshop/slides/` still describe the
    previous flow and the rest of this rule applies to them until they are rebuilt. Each session has 14 slides and
    exactly 4 audience stops (one before each concept, one before the wrap), 45–120 s each, taken from
    the teach/debrief windows already in the run sheet — never added to the 50:00. Decks are
    facilitator-only: vote answers and red-team reveals live in speaker notes. The separate overture
    (`slides/overture.html`, 3 slides, no stops) frames the method and the arc before the clock; it is
    orientation, not session content, and takes no minutes from any session.

## Conventions

- Run sheet skeleton: outcomes → before-the-room → timing table → per concept
  Objective/Say/Show/Do/Debrief/If-it-goes-wrong → cut list → demo fallback → homework → exit ticket
  → facilitator notes.
- Exercise skeleton: timebox/grouping/output → goal → inputs → steps → artifact → success signal →
  hint → stretch → debrief → facilitator notes (solution sketch + what bad looks like).
- Deck skeleton: session decks are 14 slides with 4 audience stops; the overture is 3 slides with no
  stops. Speaker notes live in `<aside class="notes">`; ~4:00 of talking per session deck. Open
  `workshop/slides/index.html`; keys are `←/→`, `s`, `o`, `f`, `p`.
- Demos that write files run in a `/tmp` copy; `starter-repo/` stays clean for the git exercises.
- Keep the workshop at 9 concepts / 3 run sheets. Anything extra goes to the parking lot or
  `workshop/README.md` "Customize it".

## Verification

- Fast loop for the repo: `cd workshop/starter-repo && npm run check`.
- Before handoff: the full acceptance list in `workshop/internal/repo-spec.md` §Acceptance, plus
  `git apply --check` on both fixtures, plus the timing table sums, plus a grep for `TODO(verify)`.
- Attendee distribution check: `workshop/internal/build-attendee-repo.sh <empty-dir>` builds the
  public repo (github.com/giatinhuynh/taskflow): `chore: initial commit` + `docs: add handouts`,
  48 tracked files, gates green, no `sessions/`, `exercises/`, `slides/`, `internal/` or root `AGENTS.md`, and no
  "seeded/workshop/exercise/facilitator" wording anywhere in it, handouts included.
- Fresh-clone check: clone the repo, run `workshop/internal/restore-starter-repo.sh`, confirm
  `git -C workshop/starter-repo log --oneline` shows `cb80394 chore: initial commit` and the tree is
  clean.
- Deck check: each session deck has 14 `.slide` and 4 `.slide--turn`; the overture has 3 slides and
  0 `.slide--turn`; every slide has `.notes`; the PDFs have 3 and 14 pages; `python3
  slides/build-pptx.py --check` exits 0; `index.html` links resolve.
- Last verified 2026-12-07 (Node 24.15.0, npm 11.12.1, vitest 3.2.x, Claude Code 2.1.251): 24/24
  tests, typecheck clean, `check:rules` 10.2%, both patches apply, patched states match the contract,
  the overture at 3 slides / 0 stops, three session decks at 14 slides / 4 stops, four PDFs (3 + 14 + 14 + 14 pages). See `workshop/internal/timing-audit.md`.

## Gotchas

- **Nested git repo:** `workshop/starter-repo/.git` is intentional (the git exercises need one
  commit). Git cannot track it, so the kit repo ships `internal/starter-repo.bundle` plus
  `internal/restore-starter-repo.sh`; a fresh clone needs that script run once. Do not initialize git
  at the workspace root — it would swallow the nested repo.
- **npm cache:** this sandbox blocks writes to `~/.npm`. If `npm ci` fails, use
  `npm ci --cache "$PWD/.cache/npm"`, then delete `.cache/` (it is gitignored).
- **`starter-repo/AGENTS.md` is teaching material** — deliberately bloated and partly wrong. It is
  not guidance for you. This file is the guide.
- **The date bug is timezone-dependent:** it reproduces after UTC midnight passes on the due date
  (after 01:00 in Rome). Fine for a midday session; set `TZ` if demoing right after midnight.
- **Fixtures are applied one at a time on scratch clones.** They are file-disjoint but applying both
  on one tree gives a state nobody designed.
- **Worktree demos create sibling directories** (`../taskflow-t1`); rehearse in `/tmp` so the kit
  folder stays clean.
- **Strong agents read the repo for answers.** Measured 2026-12-08 on Claude Code 2.1.337: a vague
  "Add sorting…" passes every `brief-1` check because the agent finds `briefs/brief-1.md` (and
  recovers it from git history if deleted). Vague prompts build working code; Lab 1.1 therefore
  measures the agent's *unstated decisions*, and its default prompt ("Add search…") has no brief.
  Hidden acceptance test: `workshop/internal/acceptance/brief-1.acceptance.test.ts`.
- **The agent volunteers planted faults.** In Session 1 runs it often mentions the README's SQLite
  claim, the missing `npm run lint`, and sometimes the `isOverdue` date logic. Run sheets say to park
  them; never confirm the date logic before Session 2's kill-a-mutant lab.
- **Live output drifts with the model.** Every live demo has a committed fallback (patch, diff stat,
  fixture output); use it instead of re-running for a clean take.
- **`node_modules/` is installed locally but gitignored.** Keep it for offline cohorts; never commit.
- **Do not add dependencies** to `starter-repo`: offline setup and the 3-minute install budget depend
  on the current four devDependencies.
- **Deck screenshots need reduced motion.** The one authored entrance (`settle`) can be caught
  mid-fade by headless captures; add `--force-prefers-reduced-motion` when screenshotting.
- **Decks are a fixed 1600×900 stage**, scaled by JS. Edit copy in `slides/session-N.html`, never the
  PDFs or the PPTX; rebuild with `slides/rebuild-pdfs.sh` and `python3 slides/build-pptx.py` after any
  deck change. The two woff2 files in `slides/assets/fonts/` are required for the look — do not strip
  them. No CDN or external image may be added: the decks must run offline.
- **The PPTX is generated and uses Arial on purpose.** Bricolage cannot be assumed on Office
  machines, so the PowerPoint export trades the typeface for portable layout (the paper/ink system,
  rules and notes survive). `build-pptx.py` needs `python-pptx`, `lxml`, `Pillow`; run it with
  `--check` after copy edits and fix any overflow it reports rather than hand-editing the .pptx.

## Recent milestones

- 2026-12-08 — Session 1 simplified: one short attendee file per lab (`handouts/START-HERE.md`,
  `lab-1.1-…`, `lab-1.2-…`, `lab-1.3-…`), plain wording, templates inside the lab; facilitator answers
  merged into `sessions/01-foundations.md`; `exercises/s1-*` removed; Lab 1.1 is 8 min. Sessions 2
  and 3 still use `handouts/lab-steps.md` and `exercises/` until they get the same treatment.

- 2026-12-08 — attendee repo published as github.com/giatinhuynh/taskflow (public template, built by
  `internal/build-attendee-repo.sh`, handouts unreadable by the agent); Lab 1.1 rebuilt around the
  agent's decision list after measuring vague vs. spec prompts; `handouts/lab-steps.md` covers the
  new flow's labs.
- 2026-12-08 — new flow: Session 1 prompting → skills → context; Session 2 the seven-step loop
  (measure, grill, prove); Session 3 bigger-than-one-session work, parallel and overnight runs,
  compounding memory. New exercises (`s1-first-skill`, `s2-write-probe`, `s2-kill-a-mutant`,
  `s3-map-a-feature`), split-the-dump moved to Session 2, context-triage / red-team / evals retired,
  new handouts (skill, map, handoff templates), concept cards and run sheets rewritten. Starter repo
  unchanged.

- 2026-12-07 — kit built end to end; starter repo, both patch fixtures, 9 exercises, 3 run sheets,
  handouts, facilitator guide and timing audit verified.
- 2026-12-07 — three rendered HTML decks with four audience stops each, a deck index, PDF exports,
  a design system (`slides/DESIGN.md`) and a PDF rebuild script.
- 2026-12-07 — editable PowerPoint versions of all three decks (`export/pptx/`), generated from the
  HTML by `slides/build-pptx.py`; speaker notes carried across, Arial for portability.
- 2026-12-07 — 3-slide overture (`slides/overture.html`) framing the method, the nine-concept arc
  and the artifacts; wired into the deck index, both export paths and the session run sheets.

## Docs index

- Program and design: `workshop/README.md`
- Facilitation: `workshop/facilitator-guide.md`
- Repo contract and answers: `workshop/internal/repo-spec.md`
- Verification record: `workshop/internal/timing-audit.md`
- Deck design system: `workshop/slides/DESIGN.md`
