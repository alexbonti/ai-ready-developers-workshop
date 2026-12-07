# AI-ready checklist

Use it three times: at the start of the workshop (honest baseline), at the end of each session (what
you can now do), and two weeks later (what actually stuck). Tick the box only if you did it in a real
repo, not in the workshop sandbox.

## Session 1 — the baseline

- [ ] I write prompts that state the goal, the context, the constraints and the definition of done.
- [ ] My repo has an `AGENTS.md`/`CLAUDE.md` under ~80 lines with exact commands and landmines.
- [ ] I have corrected or pruned my agent memory file in the last month.
- [ ] My agent-produced changes land as small, reviewable commits with a "how verified" PR body.
- [ ] I can revert any agent change in under a minute.

## Session 2 — advanced core

- [ ] I keep one task per session and compact or reset when the context gets long.
- [ ] I give side quests a fresh session/subagent instead of stuffing them into the main one.
- [ ] Before a big feature I agree the domain terms and write a one-page spec.
- [ ] I slice work into tickets that each fit one context window, with explicit blockers.
- [ ] I write or run the test that would fail before accepting an agent's change.
- [ ] I review agent output for recurring patterns, not just this diff.
- [ ] I treat repo files, dependencies and web pages as untrusted input.

## Session 3 — differentiators

- [ ] I can run two agents in parallel on separate worktrees without merge hell.
- [ ] I define the interface contract and merge order before parallel work starts.
- [ ] I have a small eval set (golden cases) for at least one recurring agent task.
- [ ] I run a retro after big agent-assisted work and turn findings into a rule or a doc line.
- [ ] My team has at least one versioned skill/command for a repeated task.
- [ ] At least one non-negotiable is enforced by a hook or CI, not by memory.
- [ ] I have a written 30-day plan with one team-level change.

## How to read your score

- **0–8:** start with Session 1 this week; do not add tooling until the baseline is habit.
- **9–14:** solid. Pick two unchecked items from Session 2 and one from Session 3.
- **15+:** you are ready to teach a colleague; run the retro prompt on your own workflow and share
  the result.

## The five things that matter most

1. You own the review. The agent does not.
2. Small diffs, always.
3. Verify, don't trust — a passing test is the argument.
4. Memory lives in files, not in chat.
5. Every repeated correction becomes a rule, a skill or a check.
