# AI-Ready Developers workshop kit — agent field guide

Read this first, then only the files a task touches. Deep docs: `workshop/README.md` (program and
philosophy), `workshop/facilitator-guide.md` (running a cohort), `workshop/internal/repo-spec.md`
(authoritative starter-repo contract and seeded faults).

If this guide disagrees with a runbook or a test, trust the executable source (`starter-repo` tests,
`scripts/check-rules.mjs`) and fix the guide.

## What this is

A facilitator kit for a three-session workshop (Module 1: 50 minutes; Module 2: about 100; Module 3: about 70) that teaches software developers to
work with AI coding agents. Each module has one runbook (facilitator) and one workbook (attendees),
and every lab runs in one runnable starter repo (`taskflow`). The slide decks are Claude Slides
artifacts and are not stored here. There is no build step at the kit root: the artifacts are
content plus one small npm project.

- Stack: Markdown (kit) · Node ≥22, TypeScript strict, vitest, npm, zero runtime deps (starter repo).
- Entry points: `workshop/README.md`, `workshop/runbooks/module-N.md`, `workshop/starter-repo/package.json`.
- Primary outputs: facilitator materials + a `taskflow` repo with one clean commit and green gates.
- Not shipped to attendees: `workshop/internal/`, `workshop/runbooks/` and this file.
  `workshop/solutions/` ships, deliberately, as the public repo's `solutions` branch.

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

After cloning the kit repo, rebuild the nested starter repo's history once, and rebuild the public
attendee repo after changing the starter repo or a workbook:

```bash
workshop/internal/restore-starter-repo.sh             # rebuild starter-repo/.git from the bundle
workshop/internal/build-attendee-repo.sh <empty-dir>  # starter repo + workbooks/, never pushes
```

## Read order by task

| Task | Read first |
|---|---|
| Change or review a module | `workshop/README.md` → `workshop/runbooks/module-N.md` → `workshop/workbooks/module-N.md` → `workshop/internal/repo-spec.md` |
| Change the starter repo or a fixture | `workshop/internal/repo-spec.md` (authoritative) → the repo's `scripts/check-rules.mjs` and `tests/` |
| Change a lab | the lab in `workbooks/module-N.md` (attendee steps) and its "answers" in `runbooks/module-N.md`, together |
| Run a cohort | `workshop/facilitator-guide.md` → the module runbook |
| Add a concept | Module plan in `workshop/README.md` → runbook → workbook (lab) → deck, in that order |

## Architecture map

| Path | Responsibility |
|---|---|
| `workshop/runbooks/` | Facilitator, one per module: timing, script, demos, cut lists, homework, and every lab's answers |
| `workshop/workbooks/` | Attendees, one per module: setup and hands-on labs only, templates inside the labs. Shipped in the public repo |
| `workshop/starter-repo/` | Runnable `taskflow` API, tests, seeded faults, `scripts/brief.sh`, ADRs, patch fixtures |
| `workshop/solutions/` | Module 2 answers (slice patch, `reviewer.md`, sample proof report) that the build script turns into the public repo's `solutions` branch |
| `workshop/internal/` | Facilitator-only: repo contract (seeded faults, mutation answers), starter-repo bundle and restore script, attendee-repo build script |
| `workshop/README.md` | Program, design rules, session summaries, sources |
| `workshop/facilitator-guide.md` | Pre-work, room setup, timing recovery, risks, assessment, tool swaps |

## Hard contracts

1. **Session shape:** Module 1: exactly 3 concepts, 50:00 total, ≥18 minutes hands-on; its timing
   table sums to 50. Module 3 (since 2026-12-10) follows its deck: 4 labs, 70:00 total, 37 minutes
   hands-on; its table sums to 70. Module 2 (since 2026-12-09) follows its deck: 8 labs, 100:00 total, 55 minutes
   hands-on; its table sums to 100. Every session has a named cut list.
2. **Session scopes are fixed (flow of 2026-12-08):** Session 1 = a prompt is a spec, skills over
   prompts, context is a budget (incl. `AGENTS.md`/memory). Session 2 = the whole loop on one feature:
   measure, grill to tickets, prototype, test-first slice, read-only reviewer, proof report,
   guardrails (deny lists and a Stop hook), commit splitting and the PR. Session 3 = work bigger than
   one session, parallel and unattended, memory that compounds. No concept is taught in two sessions;
   later sessions may only point back.
3. **`workshop/internal/` and `workshop/runbooks/` never ship.** Workbooks never reference either
   (runbooks may say "facilitator-only" but not link into `internal/`). It contains the seeded faults
   and answer keys.
4. **`starter-repo` on `main` stays green:** 24 tests, clean typecheck, `check:rules` exit 0 at
   10.2% comment ratio, one commit (`chore: initial commit`), clean working tree, 78 tracked files.
5. **Fixtures apply cleanly to `main`:** `agent-dump.patch` ≥400 insertions (currently 417);
   `review-me.patch` fails rules 2 and 3 while tests stay green. Never leave either applied.
6. **Repo facts have one source:** `workshop/internal/repo-spec.md`. Every command and path cited in
   a runbook or workbook must exist in `starter-repo/` or be clearly marked as a target file
   (e.g. `src/domain/filter.ts` *(new)*).
7. **Tool behavior is versioned:** claims about Claude Code carry "verified on 2.1.251" or a portable
   fallback. No invented flags or schemas.
8. **Language and tone:** English (US), direct, no hype, no vendor pitch.
9. **No secrets, no company code, no network at runtime.** The repo is synthetic and offline.
10. **Attendee-visible files never spoil the labs:** no "seeded", "workshop", "exercise" or
    "facilitator" wording and no answers inside `starter-repo/` or `workbooks/` — both ship in the
    public repo. Exception: third-party skills in `starter-repo/skills-library/` stay verbatim (they
    use "exercise" and "seeded" in their ordinary sense); only our own files there follow the rule.
11. **Decks carry the interaction; the runbook carries the clock.** The decks are Claude Slides
    artifacts (Module 1: 28 slides, Module 2: 30, Module 3: 23), facilitator-only (answers and poll
    reveals live in the speaker notes). Audience stops come out of the runbook's teach/debrief
    minutes — never added to the session's total.

## Conventions

- Runbook skeleton: header (deck, workbook, answers) → before the room → timing table → per part
  Say/Show/Lab/Debrief and "### Lab N.x answers" → cut list → if the demo fails → homework → exit
  ticket → facilitator notes.
- Workbook skeleton: title → lab table → setup or reminder → how every lab works → each lab as
  What and why / Steps / Done when / Stuck?, templates inline. Nothing but hands-on. Every
  command a lab needs is on the page.
- Demos that write files run in a `/tmp` copy; `starter-repo/` stays clean for the git exercises.
- Keep the workshop at 9 concepts / 3 runbooks / 3 workbooks. Anything extra goes to the parking lot or
  `workshop/README.md` "Customize it".

## Verification

- Fast loop for the repo: `cd workshop/starter-repo && npm run check`.
- Before handoff: the full acceptance list in `workshop/internal/repo-spec.md` §Acceptance, plus
  `git apply --check` on both fixtures, plus the timing table sums, plus a grep for `TODO(verify)`.
- Attendee distribution check: `workshop/internal/build-attendee-repo.sh <empty-dir>` builds the
  public repo (github.com/giatinhuynh/taskflow): `chore: initial commit` + `docs: add workbooks`,
  gates green, only `workbooks/` added, no "seeded/workshop/exercise/facilitator" wording in it.
- Fresh-clone check: clone the repo, run `workshop/internal/restore-starter-repo.sh`, confirm
  `git -C workshop/starter-repo log --oneline` shows `f8fb21d chore: initial commit` and the tree is
  clean.
- Last verified 2026-12-07 (Node 24.15.0, npm 11.12.1, vitest 3.2.x, Claude Code 2.1.251): 24/24
  tests, typecheck clean, `check:rules` 10.2%, both patches apply, patched states match the contract.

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
- **Strong agents read the repo for answers.** Measured 2026-12-08 on Claude Code 2.1.337, and again
  2026-12-10 on 2.1.341: a vague "Add sorting…" found `briefs/brief-1.md` (and recovered it from git
  history if deleted) and built the brief. So no brief is in the starter repo or its history any more:
  `scripts/brief.sh N` writes one when a lab needs it (sources in `workshop/internal/briefs/`). Vague prompts build working code; Lab 1.1 therefore
  measures the agent's *unstated decisions*, and its default prompt ("Add search…") has no brief.
  The measured numbers are in the Module 1 runbook, under Lab 1.1 answers.
- **The agent volunteers planted faults.** In Session 1 runs it often mentions the README's SQLite
  claim, the missing `npm run lint`, and sometimes the `isOverdue` date logic. Run sheets say to park
  them; never confirm the date logic; Module 2's proof-page demo (`<` → `<=`) sits right next to it.
- **Module 2's skills depend on each other.** `grill-me` only calls `grilling`, and `grill-with-docs`
  calls `grilling` and `domain-modeling`; copying one without the others fails. Verified on 2.1.339.
- **`claude -w <name>` starts from the remote's default branch, not your branch** (measured on
  2.1.340 in a clone with `origin`; a copy with no remote hid it). Lab 2.6 therefore uses
  `git worktree add .claude/worktrees/proof`, which starts from the current committed `HEAD`. Either
  way, uncommitted files are not in the worktree and it has no `node_modules`.
- **A bare "yes" at the end of `/grill-me` can start a build.** Lab 2.2's reply is scripted: "Yes, we
  share an understanding. Don't write any code; the glossary and ADR are fine." Measured on 2.1.340.
- **Module 2's skills are installed once, committed on `main`, before Lab 2.1** (workbook setup), so
  `.claude/skills/` never shows in `git status`, stays out of Lab 2.8's split, and reaches Lab 2.6's
  worktree. The starter repo itself still ships without them (Module 1 must not see them).
- **A machine with the `mattpocock-skills` plugin has these skills at user level too.** Re-measure skill
  labs with `claude -p --setting-sources project,local` so only the repo's copies load.
- **Headless runs (`claude -p`) can't answer prompts:** an `ask` rule becomes a refusal, writes into
  `.claude/` are refused even when allowed, and skills that stop to ask (`/tdd`'s seam question)
  need a follow-up `claude -p -c`. Re-measure labs with that in mind.
- **Headless test runs ignore the repo's `allow` list** in a folder that was never trusted
  interactively ("Ignoring N permissions.allow entries"). `deny`, `ask` and hooks still apply. Pass
  `--allowedTools` when re-measuring labs with `claude -p`; never edit `~/.claude.json` to fake trust.
- **A Stop hook that can never pass** is overridden by Claude Code after 9 blocks in a row (2.1.339).
- **Live output drifts with the model.** Every live demo has a committed fallback (patch, diff stat,
  fixture output); use it instead of re-running for a clean take.
- **`node_modules/` is installed locally but gitignored.** Keep it for offline cohorts; never commit.
- **Do not add dependencies** to `starter-repo`: offline setup and the 3-minute install budget depend
  on the current four devDependencies.
## Recent milestones

- 2026-12-09 — Module 2 rebuilt to match its 28-slide deck: 8 labs, about 100 minutes (probe, grill
  to tickets, prototype, test-first slice, reviewer subagent, proof report, lock it down, split and
  PR). Kill-a-mutant removed. The starter repo gained `skills-library/` (Matt Pocock's skills and
  pstack, MIT; `prove-it-works` is ours, adapted from pstack), deny/ask/allow lists in
  `.claude/settings.json`, and `proof/` in `.gitignore`.

- 2026-12-08 — kit restructured to one runbook + one workbook per module (`runbooks/`,
  `workbooks/`); `sessions/`, `exercises/`, `handouts/` and the HTML decks in `slides/` removed. The
  public repo ships `workbooks/` with a `Read(workbooks/**)` deny rule.
- 2026-12-08 — Session 1 simplified: one attendee page for the module
  (`handouts/module-1.md`: setup plus labs 1.1–1.3), plain wording, templates inside the lab; facilitator answers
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
