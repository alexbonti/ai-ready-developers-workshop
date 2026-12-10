# AI-Ready Developers workshop kit — agent field guide

Read this first, then only the files a task touches. Deep docs: `internal/README.md` (program and
philosophy, running a cohort), `internal/starter-repo-contract.md`
(authoritative starter-repo contract and seeded faults).

If this guide disagrees with a runbook or a test, trust the executable source (`starter-repo` tests,
`scripts/check-rules.mjs`) and fix the guide.

## What this is

A facilitator kit for a three-session workshop (50, about 99 and about 64 minutes) that teaches software
developers to work with AI coding agents. Each module has a runbook (facilitator), a workbook
(attendees, on screen) and a one-page take-home sheet (printed), and every lab runs in one runnable
starter repo (`taskflow`). The slide decks are Claude Slides
artifacts and are not stored here. There is no build step at the kit root: the artifacts are
content plus one small npm project.

- Stack: Markdown (kit) · Node ≥22, TypeScript strict, vitest, npm, zero runtime deps (starter repo).
- Entry points: `internal/README.md`, `internal/runbooks/module-N.md`, `public/starter-repo/package.json`.
- Primary outputs: facilitator materials + a `taskflow` repo with one clean commit and green gates.
- Layout: `public/` is everything attendees see (it becomes github.com/giatinhuynh/taskflow:
  `starter-repo/` as the first commit, `workbooks/`, and `solutions/` as the `solutions` branch).
  `internal/` is everything they never see. This file ships with neither.

## Commands

The only executable artifact is the starter repo. Run everything from `public/starter-repo/`:

```bash
npm ci                    # install; see cache gotcha below if ~/.npm is unwritable
npm test                  # 4 files, 24 tests, all passing
npm run typecheck         # tsc --noEmit, clean
npm run check:rules       # 4 deterministic rules, comment ratio 10.2%, exit 0
npm run check             # typecheck + rules + tests = end-to-end truth for the repo
PORT=4310 npm run dev     # curl -s localhost:4310/health -> {"ok":true}
```

Rebuild the public attendee repo after changing the starter repo, a workbook or a solution. Commit
first: it builds from the kit's last commit, with fixed authors and dates, so the hashes only change
when the content does.

```bash
internal/build-public-repo.sh <empty-dir>   # starter repo + workbooks/ + solutions branch, never pushes
```

## Read order by task

| Task | Read first |
|---|---|
| Change or review a module | `internal/README.md` → `internal/runbooks/module-N.md` → `public/workbooks/module-N.md` → `internal/starter-repo-contract.md` |
| Change the starter repo or a fixture | `internal/starter-repo-contract.md` (authoritative) → the repo's `scripts/check-rules.mjs` and `tests/` |
| Change a lab | the lab in `public/workbooks/module-N.md` (attendee steps) and its "answers" in `internal/runbooks/module-N.md`, together |
| Run a cohort | `internal/README.md` ("Run it") → the module runbook |
| Add a concept | Module plan in `internal/README.md` → runbook → workbook (lab) → deck, in that order |

## Architecture map

| Path | Responsibility |
|---|---|
| `public/` | Everything attendees see; `internal/build-public-repo.sh` turns it into the public repo |
| `internal/` | Everything attendees never see |
| `internal/runbooks/` | Facilitator, one per module: timing, script, demos, cut lists, homework, and every lab's answers |
| `public/workbooks/` | Attendees, one per module: setup and hands-on labs only, templates inside the labs. Shipped in the public repo |
| `public/starter-repo/` | Runnable `taskflow` API, tests, seeded faults, `briefs/brief-{1,2,3}.md`, ADRs, fixtures |
| `public/solutions/` | Module 2 answers, one file per lab (`lab-2.2-glossary.md`, `lab-2.2-adr-0003-…`, `lab-2.4-slice.patch`, `lab-2.5-reviewer.md`, `lab-2.6-proof-report.html`) that the build script turns into the public repo's `solutions` branch |
| `internal/handouts/` | One take-home sheet per module, one A4 page: the deck's takeaways and homework. `module-N.html` is the source; `pdf/` and `docx/` are made from it |
| `internal/workbooks/` | The workbooks as `pdf/` and `docx/` (made from `public/workbooks/`), for the facilitator; never shipped |
| `internal/make-print.sh` | Re-makes every `pdf/` and `docx/` (pandoc, Chrome, A4). Run it after editing a take-home sheet or a workbook |
| `internal/lab-runs/` | Recorded runs: per module and lab, each step's prompt or command and its output, the full transcripts, and the repo at the end |
| `internal/README.md` | Program, design rules, session summaries, running a cohort, sources |
| `internal/starter-repo-contract.md` | Seeded faults, mutation answers, acceptance checks |
| `internal/build-public-repo.sh` | Builds the public repo from `public/` at the kit's last commit (never pushes) |

## Hard contracts

1. **Session shape:** Module 1: exactly 3 concepts, 50:00 total, ≥18 minutes hands-on; its timing
   table sums to 50. Module 3 (since 2026-12-10) follows its deck: 3 labs, 64:00 total, 30 minutes
   hands-on; its table sums to 64. Module 2 (since 2026-12-09) follows its deck: 8 labs, about 99 minutes, 54 minutes
   hands-on; its table sums to 99. Every session has a named cut list.
2. **Module scopes are fixed (flow of 2026-12-08):** Module 1 = a prompt is a spec, skills over
   prompts, context is a budget (incl. `AGENTS.md`/memory). Module 2 = the whole loop on one feature:
   measure, grill to decisions (glossary and ADR), prototype, test-first slice, read-only reviewer, proof report,
   guardrails (deny lists and a Stop hook), and the PR for the slice. Module 3 = work bigger than
   one session, parallel and unattended, every loop compounds (retro). No concept is taught in two modules;
   later sessions may only point back.
3. **Nothing in `internal/` ships.** Nothing in `public/` references it. It holds the seeded faults
   and answer keys.
4. **`starter-repo` on `main` stays green:** 24 tests, clean typecheck, `check:rules` exit 0 at
   10.2% comment ratio, 67 files; the build makes them one commit (`chore: initial commit`).
5. **Repo facts have one source:** `internal/starter-repo-contract.md`. Every command and path cited in
   a runbook or workbook must exist in `starter-repo/` or be clearly marked as a target file
   (e.g. `src/domain/filter.ts` *(new)*).
6. **Tool behavior is versioned:** claims about Claude Code carry "verified on 2.1.341" (the version) or a portable
   fallback. No invented flags or schemas.
7. **Language and tone:** English (US), direct, no hype, no vendor pitch.
8. **No secrets, no company code, no network at runtime.** The repo is synthetic and offline.
9. **Attendee-visible files never spoil the labs:** no "seeded", "workshop", "exercise" or
    "facilitator" wording and no answers inside `starter-repo/` or `workbooks/` — both ship in the
    public repo. Exception: third-party skills in `starter-repo/skills-library/` stay verbatim (they
    use "exercise" and "seeded" in their ordinary sense); only our own files there follow the rule.
10. **Decks carry the interaction; the runbook carries the clock.** The decks are Claude Slides
    artifacts (Module 1: 27 slides, Module 2: 30, Module 3: 23), facilitator-only (answers and poll
    reveals live in the speaker notes). Audience stops come out of the runbook's teach/debrief
    minutes — never added to the session's total.

## Conventions

- The slide decks (text and speaker notes) are the source of truth; run sheets follow them.
- Runbook skeleton: header (deck, workbook, answers) → before the room → timing table → per part
  Say/Show/Lab/Debrief and "### Lab N.x answers" → cut list → if the demo fails → homework →
  facilitator notes.
- Workbook skeleton: title → lab table → setup or reminder → how every lab works → each lab as
  What and why / Steps / Done when / Stuck?, templates inline. Nothing but hands-on. Every
  command a lab needs is on the page.
- Demos and rehearsals run in a built copy of the public repo; `starter-repo/` in the kit stays clean.
- Keep the workshop at 9 concepts / 3 runbooks / 3 workbooks. Anything extra goes to the parking lot or
  `internal/README.md` "Customize it".

## Verification

- Fast loop for the repo: `cd public/starter-repo && npm run check`.
- Before handoff: the full acceptance list in `internal/starter-repo-contract.md` §Acceptance, plus
  the timing table sums, plus a grep for `TODO(verify)`.
- Attendee distribution check: `internal/build-public-repo.sh <empty-dir>` builds the
  public repo (github.com/giatinhuynh/taskflow): `chore: initial commit` + `docs: add workbooks`,
  gates green, only `workbooks/` added, no "seeded/workshop/exercise/facilitator" wording in it.
- Reproducible build: building twice from the same kit commit gives the same hashes (initial
  commit `2dce48b`, `main` `481832f` when last built).
- Last verified 2026-12-10 (Node 22.23.2, npm 10.9.8, vitest 3.2.x, Claude Code 2.1.341): 24/24
  tests, typecheck clean, `check:rules` 10.2%, the attendee build is
  clean, and every lab was dry-run.

## Gotchas

- **No nested git repo any more:** `starter-repo/` is ordinary tracked files. The one commit the labs
  need is made by `build-public-repo.sh`. Don't run `git init` inside `starter-repo/`; a nested
  `.git` would hide its files from the kit repo.
- **npm cache:** this sandbox blocks writes to `~/.npm`. If `npm ci` fails, use
  `npm ci --cache "$PWD/.cache/npm"`, then delete `.cache/` (it is gitignored).
- **`starter-repo/AGENTS.md` is teaching material** — deliberately bloated and partly wrong. It is
  not guidance for you. This file is the guide.
- **The date bug is timezone-dependent:** it reproduces after UTC midnight passes on the due date
  (after 01:00 in Rome). Fine for a midday session; set `TZ` if demoing right after midnight.
- **Strong agents read the repo for answers.** Measured 2026-12-08 on Claude Code 2.1.337, and again
  2026-12-10 on 2.1.341: a vague "Add sorting…" found the old sorting `brief-1.md` (and recovered it
  from git history if deleted) and built it. So no brief may cover what a Module 1 prompt asks for
  (sorting, search, pagination); the three in `briefs/` don't (see the repo contract, "Briefs").
  Vague prompts build working code; Lab 1.1 therefore measures the agent's *unstated decisions*.
  The measured numbers are in the Module 1 runbook, under Lab 1.1 answers.
- **The agent volunteers planted faults.** In Module 1 runs it often mentions the README's SQLite
  claim, the missing `npm run lint`, and sometimes the `isOverdue` date logic. Run sheets say to park
  them; never confirm the date logic; Module 2's proof-page demo (`<` → `<=`) sits right next to it.
- **Module 2's skills depend on each other.** `grill-me` only calls `grilling`, and `grill-with-docs`
  calls `grilling` and `domain-modeling`; copying one without the others fails. Verified on 2.1.339.
- **Every module runs in Auto mode** (since 2026-12-11): `claude --permission-mode auto`. Ask rules
  still stop (Module 2's `git commit`, measured in Labs 2.4 and 2.5), deny rules still block. Workbook
  approval lines say "If Claude asks…, say yes" so they hold in either mode.
- **No project instructions load under Claude Code's own temp folder.** Measured 2026-12-11 on
  2.1.341: in a trusted clone under `AppData\Local\Temp\claude\…`, neither `AGENTS.md` nor a
  `CLAUDE.md` reached the session (headless or in the Cursor panel). In a normal trusted folder
  `AGENTS.md` loads with no `CLAUDE.md`. Headless runs in a folder never trusted load none either.
  Record and re-measure labs in a normal, trusted folder.
- **`claude -w <name>` starts from the remote's default branch, not your branch** (measured on
  2.1.340 in a clone with `origin`; a copy with no remote hid it). Lab 2.6 therefore uses
  `git worktree add .claude/worktrees/proof`, which starts from the current committed `HEAD`. Either
  way, uncommitted files are not in the worktree and it has no `node_modules`.
- **A bare "yes" at the end of `/grill-me` can start a build.** Lab 2.2's reply is scripted: "Yes, we
  share an understanding. Don't write any code; the glossary and ADR are fine." Measured on 2.1.340.
- **Module 2's skills are installed once, committed on `main`, before Lab 2.1** (workbook setup), so
  `.claude/skills/` never shows in `git status`, stays out of Lab 2.8's PR, and reaches Lab 2.6's
  worktree. The starter repo itself still ships without them (Module 1 must not see them). Then
  `git switch -c module-2`: every Module 2 lab is committed on `module-2`, Lab 2.1's probe included;
  Lab 2.7's rules stay uncommitted until the close's `git add -A`. Switching to `main` with
  `.claude/settings.json` changed fails (`main` has no probe hook), so the close copies `.claude/settings.json` and `scripts/probe.sh` to `main`
  with `git checkout module-2 -- …` in one commit; Module 3 relies on that.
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

- 2026-12-11 (Auto mode) — Every module runs in Auto mode; workbook approval lines hold in either
  mode. Module 2: Lab 2.1 step 4 covers the editor extension, Lab 2.2 step 2 says what to type if the
  docs aren't written, the close covers a Windows worktree lock. Module 3: Lab 3.1 wording matches a
  run (the map may come straight from the brief; tickets end `resolved`); the run sheet warns about
  the Stop hook in planning sessions.
- 2026-12-11 (deck update) — Module 1: slide 11's option B, slide 12's hands-up question, slide 25's
  "In or out?" test, slide 27's note. Module 2 has 30 slides: new slide 22 "Call it: deny, ask or
  allow?" opens Ship (+1 min, 99 min). Module 3 has 23 slides: new slide 11 "Spot it" (+1 min, 64 min);
  slides 5–6 retitled "Big work, step 1/2".
- 2026-12-11 (deck final) — Module 2 aligned to the final 29-slide deck: every lab's prompt, steps
  and "Done when" match its slide; Lab 2.4 is two steps ("tell me briefly"); Lab 2.5 checks
  `disallowedTools`; Lab 2.6 points at `SKILL.md`; Lab 2.7's step 4 is "Make one test fail on
  purpose, then stop." and commits nothing; Lab 2.8 runs `/pr` then a five-rule check prompt, no
  neighbor review. Runs in `internal/lab-runs/2026-12-11-lab-2.7-then-stop/` and `-lab-2.8-check/`.
- 2026-12-11 — Lab 2.4's prompt asks for one line on the red test, waits for go, then
  "run npm run check, and commit" (step 3 checks the commit). Lab 2.6 is three steps (step 3: read
  the report and decide). Lab 2.8 reads the `/pr` body against the slide's five-point checklist
  (what, why a user wants it, how checked, what could break, how to undo) and drops the proof-page
  step. Runs in `internal/lab-runs/2026-12-11-lab-2.4-*`, `-lab-2.5-first-point/`, `-lab-2.8-pr/`.
- 2026-12-11 — Module 2 on its own branch (decks): `git switch -c module-2` at setup
  replaces Lab 2.2's `slice` branch. Lab 2.1 gets step 5 (commit the probe, undo `mess.sh` by hand);
  Lab 2.7 commits on `module-2`; the close copies the probe and rules to `main`; Lab 2.8 treats the
  probe and rules commits as setup. Re-test in `internal/lab-runs/2026-12-11-module-2-branch/`.
  Lab 2.4's `/tdd` prompt now ends "Test through GET /tasks" (no seam pick); re-test in
  `internal/lab-runs/2026-12-11-lab-2.4-seam/`.
  Lab 2.6: Claude makes the worktree itself from the `module-2` session (one prompt, plain
  `git worktree add`, report copied back); Lab 2.5 step 4 commits the first fix. Re-test in
  `internal/lab-runs/2026-12-11-lab-2.6-claude-worktree/`.
- 2026-12-11 — Branch policy: Module 1 works on `module-1` (commits `specs/search.md`, the
  skill and `AGENTS.md`; `main` keeps the original, which Module 2's Lab 2.7 and Module 3's retro
  rely on), then `git switch main`. Lab 2.6's worktree stays until the end of Module 2, then
  `git switch main`. Module 3 works on `module-3`; Lab 3.3's fix goes on `main` and is merged back.
  Re-tests in `internal/lab-runs/2026-12-11-branch-policy/`.
- 2026-12-10 — Kit follows the decks again. Module 1's demo is two pre-recorded videos
  (lazy sorting, then the spec, each followed by "list the 5 most important decisions"); Lab 1.1
  runs a lazy search prompt that lists 5 decisions without building, and pairs write a spec that
  decides them. Module 2's stage "Prove" is now "Verify" (Lab 2.6 "Send Claude to verify it";
  `/prove-it-works` and the proof page keep their names), about 98 minutes. Module 3's deck has 22
  slides. `fixtures/agent-dump.patch` removed (no lab used it).
- 2026-12-10 (later) — Module 3 drops the parallel lab: 3 labs, about 63 minutes; the retro is now
  Lab 3.3 and runs on the resumed Lab 3.2 build session. `fixtures/csv-import/build/` removed.
  `/implement-spec` stays in the 30-day plan, with its worktree and `git -C` limit noted in
  `internal/README.md`. Module 2's Lab 2.8 writes the PR for the slice instead of splitting a patch.
- 2026-12-10 — All three modules match their current decks. Module 1 reordered (Labs 1.2 and 1.3
  follow their anatomy and agent-file slides); Module 2 takes pairs or solo, fixed prompts, two fixed
  product-owner answers in Lab 2.2, the probe committed in Lab 2.1, Claude writing Lab 2.7's rules;
  Module 3 is 70 minutes and 4 labs on the 23-slide deck, with nine more Matt Pocock skills and the
  `fixtures/csv-import/` fallbacks. The briefs ship as plain files (`briefs/brief-1.md`, task comments, is
  new and no lab uses it yet), and the unused skills and the `review-me`/`injected-note` fixtures are gone.
- 2026-12-09 — Module 2 rebuilt around 8 labs (probe, grill, prototype, test-first slice, reviewer,
  proof report, lock it down, split and PR); `skills-library/` and the deny/ask/allow lists added.
- 2026-12-08 — Kit restructured to one runbook and one workbook per module; the public attendee repo
  (github.com/giatinhuynh/taskflow) is built by `internal/build-public-repo.sh`.
- 2026-12-07 — Kit built end to end.

## Docs index

- Program and design: `internal/README.md`
- Repo contract and answers: `internal/starter-repo-contract.md`
