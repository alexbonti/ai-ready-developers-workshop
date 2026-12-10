# Full attendee run, 2026-12-10

Full attendee run, 2026-12-10: Module 1, 2 and 3 in order in one fresh clone of github.com/giatinhuynh/taskflow (live main), every prompt and command from the current workbooks. Headless Claude Code (2.1.341 (Claude Code)), --setting-sources project,local. Approvals an attendee would click are given; Claude's refused edits inside .claude/ are replayed exactly. Answers a person gives are scripted (noted at each step). Times are Claude's and the commands' time only, not reading or typing.

Every prompt and command came from the workbooks as they were on that day; the run drove them
headless, so its times are Claude and command time only. People add reading, answering and
approving on top.

## Times against the boxes

| Lab | Claude and commands | Time box | |
|---|---|---|---|
| Lab 1.1 · Prompt makeover: search | 2:49 | 8 min |  |
| Lab 1.2 · Your first skill | 0:46 | 8 min |  |
| Lab 1.3 · Prune AGENTS.md | 1:53 | 6 min |  |
| Lab 2.1 · Probe | 0:52 | 7 min |  |
| Lab 2.2 · Grill and glossary | 4:12 | 8 min |  |
| Lab 2.3 · Prototype | 1:37 | 6 min |  |
| Lab 2.4 · Test-first slice | 5:44 | 8 min |  |
| Lab 2.5 · Reviewer | 2:00 | 6 min |  |
| Lab 2.6 · Prove it | 3:21 | 7 min |  |
| Lab 2.7 · Lock it down | 2:51 | 7 min |  |
| Lab 2.8 · Split and PR | 6:28 | 6 min | over |
| Lab 3.1 · Map and decide | 9:12 | 12 min |  |
| Lab 3.2 · Spec, tickets, build | 8:18 | 12 min |  |
| Lab 3.3 · Parallel tickets | 1:10 | 7 min |  |
| Lab 3.4 · Retro and encode | 1:56 | 6 min |  |

## Layout

```
README.md                 this page
module-N/0-setup/         the module's setup steps
module-N/lab-N.x-<name>/  one folder per lab: README (time, step list), one .md per step
                          (the prompt or command, then Claude's actions or the output),
                          conversation.md (every prompt and Claude's reply, in one page),
                          files/ (each file as it stood at the end of the lab, and EDITS.md),
                          transcripts/NNN.jsonl.gz (the full stream-json of each claude -p call)
repo-end-state/           the attendee repo at the end: git-log.txt, branches.txt, files/<branch>/
                          (final text of every file the run added or changed; skills left out),
                          files/not-committed/ (.scratch/ maps, tickets, specs; proof/), and
                          commits/ (every commit the run made on top of taskflow main, as a patch)
run-logs/                 the driver's progress.log, commands.log and labtimes.txt
```

Paths are rewritten: `<taskflow>` is the attendee clone, `<scratch>` the run folder.

## Findings

- **Lab 3.3 stalled after 1 minute.** `/implement-spec`'s first agent got a worktree based on
  taskflow's `main` on GitHub, not on the local `csv-import` branch, and its `git -C <worktree> ...`
  commands matched no allow rule, so the background agent was refused and stopped. Nothing was built.
  Both would happen in the room. Lab 3.4 then ran its retro on that stalled session, so it is not a
  fair measure.
- **Lab 2.8 ran 6:28 against a 6-minute box**, before any reading or approving.
- **Lab 2.5:** headless Claude can't create `.claude/agents/reviewer.md`, and the run's replay only
  handles edits, so the reviewer ran as a general agent. A test-harness gap, not a lab problem: in
  the room the attendee says yes.

## Caveats for this run

- The machine had a personal `~/.claude/CLAUDE.md`, which loads even with
  `--setting-sources project,local`. In Lab 1.3 Claude read a page it pointed to. An attendee
  machine has none, so treat Lab 1.3 as close to, not exactly, what the room will see.
- Lab 2.6: the proof folder lived in the worktree, which Step 4 removes, so `proof/report.html`
  and its evidence files are not kept. The step pages list them, and `files/` has the
  `build.mjs` Claude wrote. The next run copies `proof/` out before removing the worktree.
- Lab 2.4 and 2.8 drop the `ask` rule on `git commit` for the run only: headless Claude cannot
  answer a prompt. In the room the attendee clicks yes.

## Labs

- [Setup · module-1.md](module-1/0-setup/README.md)
- [Lab 1.1 · Prompt makeover: search](module-1/lab-1.1-prompt-makeover-search/README.md)
- [Lab 1.2 · Your first skill](module-1/lab-1.2-your-first-skill/README.md)
- [Lab 1.3 · Prune AGENTS.md](module-1/lab-1.3-prune-agents-md/README.md)
- [Module 2 setup · install the skills and commit on main](module-2/0-setup/README.md)
- [Lab 2.1 · Probe](module-2/lab-2.1-probe/README.md)
- [Lab 2.2 · Grill and glossary](module-2/lab-2.2-grill-and-glossary/README.md)
- [Lab 2.3 · Prototype](module-2/lab-2.3-prototype/README.md)
- [Lab 2.4 · Test-first slice](module-2/lab-2.4-test-first-slice/README.md)
- [Lab 2.5 · Reviewer](module-2/lab-2.5-reviewer/README.md)
- [Lab 2.6 · Prove it](module-2/lab-2.6-prove-it/README.md)
- [Lab 2.7 · Lock it down](module-2/lab-2.7-lock-it-down/README.md)
- [Lab 2.8 · Split and PR](module-2/lab-2.8-split-and-pr/README.md)
- [Module 3 setup · skills, and git commit from ask to allow](module-3/0-setup/README.md)
- [Lab 3.1 · Map and decide](module-3/lab-3.1-map-and-decide/README.md)
- [Lab 3.2 · Spec, tickets, build](module-3/lab-3.2-spec-tickets-build/README.md)
- [Lab 3.3 · Parallel tickets](module-3/lab-3.3-parallel-tickets/README.md)
- [Lab 3.4 · Retro and encode](module-3/lab-3.4-retro-and-encode/README.md)
