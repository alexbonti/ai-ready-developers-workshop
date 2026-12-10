# Session 3 — The Multipliers (runbook)

**70 min · 3 parts · pairs or solo · Claude Code**

This is your script for the session. Attendees never see it.

- **Deck:** the Module 3 Claude Slides deck (23 slides). Its speaker notes are the script; this page
  follows them and adds the clock, the answers and the fallbacks.
- **Attendee labs:** `workbooks/module-3.md`, labs 3.1 to 3.4, chained: Lab 3.1's map feeds Lab 3.2,
  Lab 3.2's spec and tickets feed Lab 3.3, and Lab 3.4 runs a retro on Lab 3.3.
- **Answers:** under each lab below. Repo facts come from the repo contract (facilitator-only).

**The story of the session:** Module 2 took one change round the loop: measure, decide, build, prove,
ship. Today multiplies that loop three ways. Bigger: one feature across many sessions, carried by a
map. Wider: many agents at once, each in its own worktree, each held by the Module 2 harness.
Compounding: a retro turns each correction into a fix every later session meets. Everyone works the
same feature, `briefs/brief-3.md` (CSV bulk import), and every lab has a prepared fallback.

## By the end they can…

1. **Work bigger than one session:** chart a feature with `/wayfinder` as a map of decision tickets,
   answer one ticket per fresh session until nothing is left to decide, then go `/to-spec` →
   `/to-tickets` → `/implement`.
2. **Run agents in parallel and unattended:** read the tickets' blocking edges for collisions, start
   `/implement-spec`, walk away, and review the branch it built with the check, not its word.
3. **Make every loop compound:** run `/retro`, put the fix in the first place the five questions
   point to, prove it in a fresh session, and commit it where the team gets it.

## Before the room

| What | Detail |
|---|---|
| Attendee setup | The same `taskflow` clone, on `main`, clean, with Module 2's skills and Lab 2.7's deny rule and Stop hook committed on `main`. `briefs/brief-3.md` is in the repo. |
| Your laptop | One finished map for `brief-3` (Lab 3.1 rehearsed), and one `/implement-spec` run rehearsed end to end. Keep that run's branch: it's your fallback for Lab 3.3's check and Lab 3.4's retro. |
| Fallbacks (committed in the repo) | `fixtures/csv-import/map/`: `brief-3` fully mapped, the Lab 3.2 fallback. `fixtures/csv-import/build/`: a spec and three build tickets (two independent, one blocked by both), the Lab 3.3 fallback. |
| Print | The take-home sheet, `handouts/module-3.html`, one per attendee (one A4 page, single-sided; print from a browser at 100%, no headers or footers). Plus 3–4 spare printed workbooks; everyone else reads the workbook on screen. |

**Measured run times** (headless `claude -p`, Claude Code 2.1.341, 2026-12-10; a real room adds
reading, typing and approvals):

| Lab | Claude's time | What it means for the room |
|---|---|---|
| 3.1 | Chart 87 s; three ticket sessions about 4.5 min in all | Fits in 12 minutes with an owner who answers quickly |
| 3.2 | About 9 min (spec 2.5, tickets 1.3, `/implement` about 5) | Tight: the build may still run when Lab 3.3 starts; the workbook allows it |
| 3.3 | `/implement-spec`: 11 min after Lab 3.2, 14 min on the prepared set | It never finishes inside the 7-minute lab; that's the design. The check happens at the close |
| 3.4 | `/retro` 60 s; making one fix 71 s; fresh-session proof 31 s | Fits in 6 minutes |

## Timing

| Time | Min | Part | What happens |
|---|---|---|---|
| 0:00–0:03 | 3 | Open | Title, poll (slide 2: hands for A/B/C, tally), the skills install runs (slide 3), multiply (slide 4) |
| 0:03–0:22 | 19 | 1. Bigger | Teach 5 (map, one ticket per session: slides 5–6) · **Lab 3.1** 12 (slide 7) · debrief 2 |
| 0:22–0:38 | 16 | Build chain | Teach 2 (to-spec → to-tickets → implement: slide 8) · **Lab 3.2** 12 (slide 9) · debrief 2 |
| 0:38–0:54 | 16 | 2. Parallel | Teach 5 (slides 10–12) · **Lab 3.3** 7 (slide 13; started, runs in the background) · AFK night and morning review 3 (slides 14–15) · debrief 1 |
| 0:54–1:04 | 10 | 3. Compound | Teach 3 (retro, where the fix lives: slides 16–17) · **Lab 3.4** 6 (slide 18) · share with the team 1 (slide 19) |
| 1:04–1:10 | 6 | Close | Keep learning 1 (slide 20) · takeaways 1 (slide 21) · your next 30 days 3 (slide 22) · thanks and "your Lab 3.3 branch is waiting" 1 (slide 23) |

Hands-on: 37 minutes (12 + 12 + 7 + 6). If you'd rather hold the Lab 3.3 debrief at the close, when
the runs have finished, take its minute from slide 22 and keep the total at 70.

## Open (0:00–0:03)

**Say (slide 1, 30 s):** "Module 2 took one change all the way round the loop. Today we multiply it
three ways: work bigger than one session, many agents at once, and every loop compounds, so the same
mistake never costs you twice. You can ship without anything in this module, but every month you
skip it, you re-explain the same things."

**Poll (slide 2, 45 s):** "Where does working with AI slow you down most? A: the task is too big, and
Claude loses track before it's done. B: you wait on one agent and watch it. C: you repeat yourself,
fixing the same mistakes every week." Hands for each; write the three numbers where the room can see
them. "Today covers all three: A is part one, B is part two, C is part three." The biggest number
tells you where to slow down; come back to it on the takeaways slide.

**Do (slide 3):** "Run the **whole** setup block at the top of the workbook, not just the lines on
this slide." The block installs the nine skills and commits them on `main`, then moves
`"Bash(git commit:*)"` from `ask` to `allow` in `.claude/settings.json` and commits that: today's
runs commit many times, unattended. `git push` stays denied. It takes about a minute and runs while
you talk. Check a few screens: `ls .claude/skills` shows wayfinder, research, to-spec, to-tickets,
implement, code-review, implement-spec, retro and writing-for-agents.

**Say (slide 4, 1 min):** "You have the loop. Now multiply it. Bigger: work that outgrows one context
window, planned as a map. Wider: several agents, each in its own worktree, each held by the guardrails
and hooks you built in Module 2. Compounding: a short retro turns each correction into a rule, a check
or a skill, committed for the whole team. Each multiplier is only safe because of what Module 2 put in
place."

## Part 1 — Bigger (0:03–0:22)

**Say (slide 5, 3 min):** "A context window is a hard budget. When a job is too big for one session,
you don't push harder: you break it into questions and settle one per session. In Lab 2.2 you grilled
one feature in one session; `/wayfinder` is for when the grilling won't fit in one." Point at the
example map: it's plain Markdown in `.scratch/`. "The map is an index: each decision is one line,
linked to the ticket that holds the reasoning, and what can't be pinned down yet waits under 'Not yet
specified'. Each ticket is a question, and you own the decisions by answering them. Charting settles
nothing: wayfinder asks where you want to end up, writes the map and the tickets, and stops."

Facilitator detail: the map has five sections (Destination, Notes, Decisions so far, Not yet
specified, Out of scope). The test for ticket or fog is "can you state the question precisely now?",
not "can you answer it?". Each ticket fits one session and has a type. `taskflow` already sends
tickets to local Markdown in `.scratch/` (`docs/agents/issue-tracker.md`), which git ignores, so no
`/setup-matt-pocock-skills` is needed.

**Say (slide 6, 2 min):** "One ticket per session. A fresh session runs `/wayfinder` with your map
and does five things: loads the map, not every ticket; claims one ticket, the one you name or the
first open one with no blockers; resolves it the way its type says; records the answer, closes the
ticket and adds one line to the map; adds any new tickets and stops." Point at the table: grilling
(the default, a conversation with you), prototype (a quick build to see it), research (a subagent
reads docs and APIs alone), task (work a decision waits on). "Grilling and prototype need you. The
agent never answers its own questions." Never more than one ticket per session, except research.

**Lab 3.1 (12 min, slide 7):** `workbooks/module-3.md`, Lab 3.1. Pairs: the **owner** answers
Claude's questions about the feature; the **driver** types and plays skeptic ("can we state it
precisely now? Then it's a ticket; if not, it goes under Not yet specified"). Solo attendees play
both. Step 1, about 5 minutes: chart the map from `briefs/brief-3.md`. Steps 2–3: one ticket per fresh
session until nothing is left to decide. No building.

Calls: at 5:00, "Chart should be done; start working tickets, one per fresh session." At 12:00,
bring the room back.

**Debrief (2 min):** "How many tickets did your map end up with? And which question turned out to be
fog, not a ticket?" Take two answers. Close: "The map is finished, nothing left to decide. Now what?"

### Lab 3.1 answers

- **Expected map:** three grilling tickets. The brief's "Already settled" and "Still open" sections
  are sized for that; `/wayfinder` charted exactly three in three of three measured runs (2.1.340 and
  2.1.341, 2026-12-10). Tickets 01 and 02 have no blockers; 03 is blocked by both.
  1. **What does an apply do with valid rows when some rows are invalid?** Expected decision: all or
     nothing. Any row error means the apply creates nothing and returns the row report.
  2. **What does the `idempotencyKey` protect against, and what does a replay return?** Expected:
     optional, global, ignored on dry runs, recorded only by a successful apply; the same key with an
     identical `projectId` and `csv` replays the stored response with `replayed: true`; a mismatch is
     `409`.
  3. **What are the response body and status code for each case?** Expected: one envelope
     `{ dryRun, replayed, plan, errors, created }`; dry run `200`, apply `201`, apply rejected for row
     errors `422`, replay the stored `201`, key mismatch `409`, request-level errors `400`.
  Other answers are fine if they're decided and recorded; the prepared map
  (`fixtures/csv-import/map/map.md`) is one complete set.
- **Fog vs. ticket:** "How big can one import be?" is the classic fog: nobody can state it precisely
  yet, and the brief rules other file sizes out of scope. A good debrief answer names a question that
  moved from "ticket" to "Not yet specified" or "Out of scope" when the driver pushed.
- **What bad looks like:** a to-do list ("build parser, build endpoint, write tests") with no
  decisions; Claude answering its own tickets; two tickets in one session; code in `.scratch/`.
- **Watch for:** Claude offering to skip the map or answer everything now ("Write the map and its
  tickets, and stop"), or starting to write code ("Stop. We are only deciding"). No `/handoff`: the
  map is the handoff. Skills won't load: write the map by hand from the template in the workbook.
- **Out of time:** note what's open; Lab 3.2 starts from the prepared map, so nobody falls behind.

## Build chain (0:22–0:38)

**Say (slide 8, 2 min):** "Wayfinder plans; it doesn't build. The map is done when the way is clear,
and the pull to start building is the sign you've reached its edge. Then three skills, in order.
`/to-spec` turns the finished map into one spec, with no new questions except where the tests go.
`/to-tickets` splits the spec into small build tickets, each a thin slice that works end to end and
fits one session; you approve the list. `/implement` builds one ticket test-first, commits it, then
runs `/code-review`. Recognise it? It's the Module 2 loop, packaged."

Facilitator detail: `/to-spec` writes a problem statement, user stories, implementation and testing
decisions, and what's out of scope. `/to-tickets` makes tracer-bullet tickets (the term is from *The
Pragmatic Programmer*) with blocking edges. If everything is already decided in one thread, skip the
map and start at `/to-spec`.

**Lab 3.2 (12 min, slide 9):** `workbooks/module-3.md`, Lab 3.2. Same pairs. Start from the Lab 3.1
map; didn't finish it? Copy in the prepared map with the command in the workbook. Steps: a fresh
session with only the map's path (2 min); `/to-spec` (3 min); `/to-tickets`, the owner approves (2
min); a new session, `/implement` on the smallest ticket whose "Blocked by" says none (5 min); then ask
Claude to tick the criteria and close the ticket. At 12:00, bring the room back.

**Debrief (2 min):** "What did the fresh session ask that your map should have answered?" Take two
answers. Close: "You built one ticket while you watched. The rest don't need you watching."

### Lab 3.2 answers

- **Expected result:** `.scratch/<name>/spec.md`; three build tickets, each with a **Blocked by**
  line (sometimes in a sibling folder such as `.scratch/<name>-build/issues/`); one commit for the
  smallest ticket, reviewed by `/code-review`; that ticket's file says `Status: done` with its criteria
  ticked. In the measured run the tickets were dry run, apply all-or-nothing, and idempotency replay
  and conflict.
- **The fresh-session gap is the lesson:** whatever it asks that the map should have answered
  (usually where the tests go, or a term the map used without defining) goes back into the map.
  Fix the map, not the session.
- **Closing the ticket matters:** `/implement` stops at the commit and doesn't touch the ticket, and
  Lab 3.3's `/implement-spec` reads ticket status from the tracker, not from memory. An open ticket
  gets built twice.
- **Watch for:** `/to-spec` asking design questions means the map wasn't finished: answer briefly or
  use the prepared map. `/implement` asking where to test: take its recommendation. Both answers were
  needed in the measured run (two rounds on seams).
- **Out of time:** let the build finish while Lab 3.3 starts; Lab 3.3 has a fallback.

## Part 2 — Parallel (0:38–0:54)

**Say (slide 10, 2 min):** "So far one agent works while you watch. That's wall B. Part one made the
work small and decided, so the build tickets can spread out. Several agents at once, each on one
ticket, each with a fresh context. Each in its own worktree, a separate copy of the repo on its own
branch, and because your Module 2 settings are committed, the harness comes with it. What runs in
parallel is building, not deciding: decisions still go through you." Point at the diagram: split,
build in isolation, merge in dependency order onto one branch, review, you decide.

Facilitator detail: five agents on grilling tickets would just queue on the same owner. The cost of
parallel: more tokens, and more work coming back to review at once.

**Say (slide 11, 2 min):** "Two ways; the difference is who hands out the tickets. You dispatch: one
session per ticket with `claude -w <name>` and `/implement`, and you track what's ready. Good when you
want to review each ticket as it lands. Or an orchestrator dispatches: `/implement-spec` gives each
ready ticket to a subagent in its own worktree, merges, then runs `/code-review` once over the whole
thing. That's the next lab. Either way, collisions are decided in the plan, not fixed in a merge:
agree the shared shapes, give every shared file one owner, merge in dependency order."

Facilitator detail: `claude -w` starts its worktree from the remote's default branch in a clone with
a remote (measured on 2.1.340), which is why Lab 2.6 made its worktree by hand. Two tickets touching
the same file need a blocking edge between them.

**Say (slide 12, 1 min):** "Unwatched, not unguarded. The deny list holds in every worktree: no push,
no `rm -rf`, no `.env`. The Stop hook holds: no agent says 'done' with the check red. And each run
comes back with proof: you review evidence, not a chat log. That's why Module 2 came first."

**Lab 3.3 (7 min, slide 13):** `workbooks/module-3.md`, Lab 3.3. Pairs (the driver runs it, the
navigator checks the plan), or solo. Step 1, 3 minutes: open the build tickets, read every
**Blocked by** line, list the files each will touch, and name any collision risk. Step 2, 1 minute:
start `/implement-spec` with the spec, saying the smallest ticket is already built. Step 3: leave it
running. After 4 minutes, move on even if runs are still going; that's the point.

**Say (slide 14, AFK night, 1.5 min, no demo):** "AFK, away from keyboard: you start the run and
leave. Your Lab 3.3 run is doing exactly this. Before you leave, settle the decisions: an agent left
alone picks a default and builds on it, coherently, in the wrong direction. Overnight, each agent is
isolated in its own worktree or sandbox, and the tests, the Stop hook and the deny list watch for you.
By morning: commits on a branch, not merged and not pushed." Sandcastle (Matt Pocock's library, one
container per agent) is a mention only: it needs Docker or another sandbox set up first.

**Say (slide 15, the morning after, 1.5 min):** "An agent reviews first, then you decide. `/code-review`
checks the diff against your standards and the spec before you read a line; `/implement-spec` already
ran it, so your findings are waiting. Prove it yourself: `npm run check` on the branch, or
`/prove-it-works` for a proof page. Keep, rework or discard. And fix the setup, not just the code: the
same mistake twice means the harness is missing something. That's part three."

**Debrief (1 min):** "Hands up if your run hit `git push` refused, or stalled on a command." Both are
the harness working; the fixes are in the answers below. (Or hold this minute for the close, when the
runs have finished; see the timing note.)

### Lab 3.3 answers

- **End state (checked at the close):** an integration branch made by `/implement-spec`;
  `npm run check` green on it; `git log --oneline --graph` shows one merge per ticket; every ticket
  file says `Status: done`. Measured: 76 tests on the branch after Lab 3.2's own tickets, 56 on the
  prepared set, all three tickets done both times.
- **It won't finish in 7 minutes,** and it isn't meant to: 11 and 14 minutes in the measured runs. It
  runs through Parts 2 and 3; that's the AFK lesson in miniature.
- **A healthy plan (step 1):** independent tickets touch different files; any two that share a file
  have a blocking edge. The prepared set is the model: 01 dry run and 02 key store are independent and
  touch different files; 03 apply and replay is blocked by both.
- **Fallback** (didn't finish Lab 3.2, or the tickets share files, or have no blocking edges):
  `git switch -c lab-3-3 main`, then `cp -r fixtures/csv-import/build .scratch/csv-import-build`, then
  `/implement-spec .scratch/csv-import-build/spec.md`. Tested end to end.
- **Watch for:**
  - `git push` refused: correct, the deny list keeps the work local.
  - A subagent stalled on a refused command: background subagents can't stop to ask. Add the
    command to `allow` (never to get past a `deny`), commit it, and tell Claude to carry on.
  - No Stop hook in settings: they skipped Lab 2.7's last step; the workbook says how to add it.
  - Finished in minutes with no subagents: the tickets were one straight chain. Use the prepared set.
  - `.scratch/` is gitignored, so it exists only in the main checkout: subagents in worktrees need
    absolute paths to the spec and tickets. `/implement-spec` handled it in the measured runs, but
    it's a common `/retro` finding in Lab 3.4.

## Part 3 — Compound (0:54–1:04)

**Say (slide 16, 2 min):** "This is the part people skip, and where the multiplying really happens.
You don't get faster by typing faster; you get faster because the same mistake never costs you twice.
If you corrected Claude on the same thing twice, the harness is missing something, so end each loop
with a two-minute retro: where did you step in, will it happen again (yes, the next session won't
remember), and where does the fix live? Quick: give me one correction you made in Module 2's labs."
Take one or two (a filter question Claude guessed, a test with no fixed date, a reviewer that only
praised, a commit that only passed because a later one existed). "The skill is `/retro`. You run it;
it never runs on its own. It suggests, most severe first; you choose."

**Say (slide 17, 1 min):** "Where should the fix live? Ask in order and stop at the first yes. Did
Claude go somewhere it should never go? A limit in settings. Could a test or lint catch it? An
automated check. Does it need judgement? A reviewer rule. Did Claude miss something it should have
read? A one-line pointer in `CLAUDE.md`. Do you keep repeating a step? A skill. The most common
mistake is jumping to four for something one or two could enforce. Mechanical gets a check, not a
sentence."

Facilitator detail: the order is the point. A limit blocks the action before it happens, a check
fails the run, a reviewer rule is applied every review, a pointer is only read, and a skill only helps
when someone calls it. In `taskflow`, the reviewer rule goes in the Lab 2.5 subagent.

**Lab 3.4 (6 min, slide 18):** `workbooks/module-3.md`, Lab 3.4. Pairs, then swap and review. Go back
to the Lab 3.3 session (still running? let it finish, or use the Lab 3.2 session); `/retro` (2 min);
pick one suggestion and check its place with the five questions (1 min); make it, show it working in
a fresh session without mentioning it, and commit it on `main` (3 min). Then swap with the next pair
and review each other's commit. At 6:00, bring the room back: "What did you fix, and where did it end
up?" Take two answers.

**Say (slide 19, share with the team, 1 min):** "Everything you set up today is files and tickets.
Commit `.claude/`: settings, hooks, skills, the reviewer and `CLAUDE.md` reach everyone on the next
pull; review harness changes like code. Move maps and tickets from `.scratch/` to your team's tracker.
Package your skills as a plugin to carry them across repos; personal settings stay in
`settings.local.json` and `~/.claude`. Retro together every week or two, agree one fix and who owns
it. So: which rule would have saved your team's worst day last month?" Pause. "That's your first
commit. Make it this week."

### Lab 3.4 answers

- **What `/retro` suggested in the measured run** (on the Lab 3.3 session, seven suggestions, most
  severe first), with where each belongs:
  1. Worktree and permission friction cost four failed subagent launches → question 1: an `allow`
     entry for the command the subagents needed (never loosen a `deny`).
  2. `check:rules` rule 2 flags the word "as" in comments → question 2: fix the check's regex so it
     skips comments. A strong answer: the check is the fix, not a sentence about it.
  3. `AGENTS.md` names commands that don't exist → delete the wrong lines (Module 1, Lab 1.3); if
     anything replaces them, a pointer to `package.json`, not a list that can go stale.
  4. ADR 0001's wording ("two `Map` instances") made the reviewer report noise → reword the ADR; the
     reviewer reads it.
  5. Specs and tickets are invisible inside worktrees (`.scratch/` is gitignored) → question 4: one
     line in `docs/agents/issue-tracker.md`.
  6. Subagents can finish with failing checks (the Stop hook doesn't cover subagents) → question 2:
     a `SubagentStop` hook running the same check (the retro's suggestion; not measured here, so
     try it on your Claude Code version before you recommend it).
  7. The coordinator `cd`-ed into a worktree and stayed there → question 5: a step in the
     `implement-spec` skill.
  Expect different suggestions in the room; the point is the placement, not the list.
- **A good commit:** one fix in one place; the message says what went wrong and how the fix was
  checked; a fresh session shows it working without being told about it. Committed on `main`
  (`git switch main` first), so every later session and worktree gets it.
- **Watch for:** a fix in two places (a rule and a sentence: keep the stronger one), and `CLAUDE.md`
  lines that state something a command could measure (send them back to question 2).
- **Nothing fits?** Use a correction from Module 2.

## Close (1:04–1:10)

**Say (slide 20, keep learning, 1 min):** "Nobody knows where this is heading, including the people
building the tools. The skills in this course changed several times while we wrote it, so the habit to
leave with is learning. Anthropic Academy is free: Claude Code 101, Claude Code in Action for long
hands-off sessions, AI Fluency for managers and teammates. Matt Pocock wrote most of today's skills;
Lauren Tan wrote pstack, where prove-it-works came from; Addy Osmani writes about agentic engineering.
And the books the skills take their words from: Ousterhout, Feathers, Evans, Beck, Hunt and Thomas."
Courses at anthropic.skilljar.com; docs at code.claude.com change often, so check them rather than old
posts.

**Say (slide 21, takeaways, 1 min):** read the six; don't re-teach them. "Remember the poll? Start
with the part that fixes your own wall. Which one will you use first on Monday? That becomes day one
of your 30 days."

**Do (slide 22, your next 30 days, 3 min):** "This is the whole module again, once, on your own code.
Day one: one real feature from your backlog, and the date you start. 'Soon' is not a date." Give them
a minute to write it, then say it to a neighbour. Model an honest one: one feature, small enough to
finish in a month. Remind them week three only runs behind the Module 2 harness, and the morning review
is not optional.

**Say (slide 23, 1 min):** "Thank you. One last thing: your Lab 3.3 branch is waiting. Read the
`/code-review` findings, and run `npm run check` yourself before you keep any of it." Stop there. No
summary, no bonus demo. If anyone asks what to do first, the answer is their day one.

**Exit ticket:** "Your day one: which feature, and what date?"

**Homework (your next 30 days, slide 22):**

| When | Do |
|---|---|
| Day 1 | Pick one real feature from your backlog and write the date you start. |
| Week 1 | Map it: `/wayfinder`, then answer its tickets, one fresh session each, until nothing is left to decide. |
| Week 2 | Build one ticket by hand: `/to-spec`, `/to-tickets`, then `/implement` the smallest ticket, and close it. |
| Week 3 | Let the rest run AFK: start `/implement-spec` before you leave; in the morning, read `/code-review` and run the check. |
| Week 4 | Retro and share: `/retro` on that run, commit one fix to the team's harness, bring it to a team retro. |

## If you're running late

| Behind by | Cut | Keep |
|---|---|---|
| 2 min | Slide 10's diagram walk-through; one sentence instead | Slides 11–12 and Lab 3.3's plan step |
| 3 min | Slides 14–15 shrink to one minute: "start it before you leave; review it with `/code-review` and the check" | Lab 3.3 itself |
| 4 min | Lab 3.1 stops after one ticket; everyone continues from the prepared map | Lab 3.2's fresh-session step |
| 5 min | Slide 20 (keep learning); send the links in the follow-up message | Slide 22 and the exit ticket |

Never cut the close's "your Lab 3.3 branch is waiting" line: it's where they check the run with
their own eyes.

## If the demo fails

There is no live demo; the risks are the labs, and each has a prepared starting point.

- **Lab 3.1 (skills won't load or the room is out of time):** write the map by hand from the
  workbook's template, or go straight to Lab 3.2 with `fixtures/csv-import/map/`.
- **Lab 3.2 (no finished map):** `cp -r fixtures/csv-import/map .scratch/csv-import-map`, as in the
  workbook.
- **Lab 3.3 (no usable tickets, or the run fails):** the prepared set in `fixtures/csv-import/build/`
  on a `lab-3-3` branch. If runs can't start at all, show your rehearsed branch: `git log --graph`,
  `npm run check`, the `/code-review` findings.
- **Lab 3.4 (no Lab 3.3 session):** run `/retro` on the Lab 3.2 session instead; failing that, use a
  correction from Module 2.

## Notes

- **On AFK runs.** Present them as the payoff of everything before: decided maps, small tickets,
  test-first builds, and a harness that makes pushing impossible without a human. Never demo an
  unattended run with push access.
- **Background subagents can't answer prompts.** The repo's allow list covers what
  `/implement-spec`'s subagents run; anything else stalls them. Add to `allow`, never weaken `deny`.
- **Don't leak.** The repo contract and the answers above are facilitator-only. The prepared map and
  build set are in the attendee repo on purpose, as fallbacks.
