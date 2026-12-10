# Re-measure: Labs 2.4 to 2.6 with a store-level seam, 2026-12-10

Full attendee run, 2026-12-10: Module 1, 2 and 3 in order in one fresh clone of github.com/giatinhuynh/taskflow (live main), every prompt and command from the current workbooks. Headless Claude Code (2.1.341 (Claude Code)), --setting-sources project,local. Approvals an attendee would click are given; Claude's refused edits inside .claude/ are replayed exactly. Answers a person gives are scripted (noted at each step). Times are Claude's and the commands' time only, not reading or typing.

Every prompt and command came from the workbooks as they were on that day; the run drove them
headless, so its times are Claude and command time only. People add reading, answering and
approving on top.

## Times against the boxes

| Lab | Claude and commands | Time box | |
|---|---|---|---|
| Lab 2.4 · Test-first slice (store seam) | 2:49 | 8 min |  |
| Lab 2.5 · Reviewer | 1:15 | 6 min |  |
| Lab 2.6 · Prove it | 2:22 | 7 min |  |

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

## Caveats for this run

- Lab 2.4 drops the `ask` rule on `git commit` for the run only: headless Claude cannot answer a
  prompt. In the room the attendee clicks yes.
- Lab 2.5: headless Claude can't create `.claude/agents/reviewer.md`, so the reviewer ran as a
  general agent with the same brief.
- The machine's personal `~/.claude/CLAUDE.md` loaded too; Claude mentions a "handbook" because of
  it. An attendee machine has none.
- `files/proof/` in Lab 2.6 is the whole proof folder, kept this time: open `report.html`.

## Labs

- [Setup](module-1/0-setup/README.md)
- [Lab 2.4 · Test-first slice (store seam)](module-2/lab-2.4-test-first-slice-store-seam/README.md)
- [Lab 2.5 · Reviewer](module-2/lab-2.5-reviewer/README.md)
- [Lab 2.6 · Prove it](module-2/lab-2.6-prove-it/README.md)
