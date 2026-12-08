# AI-ready checklist

Use it three times: at the start of the workshop (honest baseline), at the end of each session (what
you can now do), and two weeks later (what actually stuck). Tick the box only if you did it in a real
repo, not in the workshop sandbox.

## Session 1 — foundations

- [ ] I write prompts that state the goal, the context, the constraints and the definition of done.
- [ ] I have turned at least one prompt I kept retyping into a skill, and it loads on its own.
- [ ] I install skills one at a time, read them first, and delete the ones I do not use.
- [ ] I watch the context % and start fresh or hand off before the session gets heavy.
- [ ] My repo has an `AGENTS.md`/`CLAUDE.md` under ~80 lines with exact commands and gotchas.
- [ ] My agent memory holds decisions and traps, not state.

## Session 2 — the loop and measurement

- [ ] A probe tells me the real repo state at the start of every session, including what it cannot check.
- [ ] Before a feature I grill the plan one question at a time and write a short spec.
- [ ] New domain terms go in a glossary; real decisions become ADRs.
- [ ] I slice work into tickets that each fit one session, with explicit blockers.
- [ ] I do not debug before I have one command that goes red on the bug.
- [ ] I have broken code on purpose to check a test catches it.
- [ ] `git push` needs my approval, and agent changes land as small commits that are safe to undo.

## Session 3 — the multipliers

- [ ] I plan big work as a map: destination, decisions linked to tickets, fog, out of scope.
- [ ] I hand off heavy sessions with a short doc that links instead of copying.
- [ ] I can run two agents in parallel on separate worktrees without merge hell.
- [ ] Any unattended run I start commits locally, never pushes, and gets reviewed.
- [ ] I write traps with Why and How to apply, and keep longer reasoning in a vault.
- [ ] At least one non-negotiable is enforced by a hook or CI, not by memory.

## How to read your score

- **0–8:** start with Session 1 this week; do not add tooling until the baseline is habit.
- **9–14:** solid. Pick two unchecked items from Session 2 and one from Session 3.
- **15+:** you are ready to teach a colleague; walk them through your skills, probe and map.

## The five things that matter most

1. You own the review. The agent does not.
2. Small diffs, always.
3. Verify, don't trust — a passing test is the argument.
4. Memory lives in files, not in chat.
5. Every repeated correction becomes a rule, a skill or a check.
