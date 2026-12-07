# Concept cards

Nine cards, one per concept. Print 2-up, cut, and hand one set per pair at the start of each session.
Each card is the whole concept in one screen: the idea, when to reach for it, three moves, the
failure mode, and the Monday action.

The three rules: **you own the review; small diffs; verify, don't trust.**

---

## 1.1 · Prompting as specification (Session 1)

**Idea:** a prompt is a spec, not a wish. The agent is not reading your mind; it is reading your
constraints.

**Use it when:** any change bigger than a one-line fix, and always when you catch yourself writing
"make it better".

**Three moves:** state the goal and the *why*; give context (files, current behavior, constraints);
define done (tests, typecheck, diff size, what must not change).

**Failure mode:** the agent confidently solves a different problem. The fix is a smaller prompt, not
a bigger one.

**Monday action:** rewrite your next prompt with the five-part template in `prompt-template.md`.

---

## 1.2 · The repo is the agent's memory (Session 1)

**Idea:** durable knowledge belongs in files the agent reads every session, not in a chat you close.

**Use it when:** starting a repo, onboarding an agent, or repeating the same correction twice.

**Three moves:** keep `AGENTS.md`/`CLAUDE.md` under ~80 lines with exact commands, an architecture
map, conventions and landmines; prune it when it grows; delete rules nobody follows.

**Failure mode:** the file rots into documentation nobody reads, and the agent ignores all of it.

**Monday action:** add one gotcha and one exact command to your repo's agent file.

---

## 1.3 · Git as the safety net (Session 1)

**Idea:** agent velocity is only safe if every change is revertable and every diff is reviewable.

**Use it when:** an agent produces more than one logical change, or you cannot explain the diff in
one sentence.

**Three moves:** one logical change per commit; PRs under ~400 lines; a PR body that says how it was
verified. Mark one-way doors (data, external services, security) and slow down there.

**Failure mode:** one giant commit that cannot be bisected or reverted.

**Monday action:** split your next agent change into reviewable commits before you open the PR.

---

## 2.1 · Context engineering (Session 2)

**Idea:** output quality is a function of what is in the window. More context is not better context.

**Use it when:** a session gets long, the agent repeats itself, or it "forgets" a decision from 30
turns ago.

**Three moves:** keep one task per session; compact right after the conversation becomes a document;
give a side quest a fresh subagent instead of stuffing it into the main window.

**Failure mode:** context bloat silently produces worse work at higher cost, and nobody notices until
review.

**Monday action:** measure your next long session and pick the point where you should have compacted.

---

## 2.2 · Domain language → spec → tickets (Session 2)

**Idea:** you cannot implement what you cannot name. Agree the words, then the destination, then the
slices.

**Use it when:** the request is ambiguous, the feature is big, or two people describe it differently.

**Three moves:** grill the idea one question at a time and write the terms down (`GLOSSARY.md`,
ADRs); write a one-page spec as the destination; cut it into tickets that each fit one context window
with explicit blockers.

**Failure mode:** the agent makes product decisions you never approved, and they are plausible.

**Monday action:** before your next big prompt, spend ten minutes naming things and writing the spec.

---

## 2.3 · Verification and trust (Session 2)

**Idea:** generation is cheap; verification is the bottleneck. Review the system that produced the
code, not only the code.

**Use it when:** always. Especially when the diff is large and looks right.

**Three moves:** write or run the test that would fail before you accept the change; review for
patterns that will recur (then add a rule); treat repo content, dependencies and web pages as
untrusted input.

**Failure mode:** rubber-stamping a large diff because it is formatted well.

**Monday action:** add one deterministic check to your review checklist this week.

---

## 3.1 · Orchestration and parallel delivery (Session 3)

**Idea:** multiple agents are a scheduling problem, not a prompting problem.

**Use it when:** the work splits along file boundaries and each slice has a clear contract.

**Three moves:** one worktree and one ticket per agent; define the interface and merge order before
starting; give background runs a done-contract (tests green, diff size, what to do on failure).

**Failure mode:** parallel agents edit the same files and you spend the afternoon resolving merges.

**Monday action:** pick one ticket and split it into two independent, contract-bound slices.

---

## 3.2 · Evals and the retro loop (Session 3)

**Idea:** you cannot improve what you do not measure. Your review comments are the raw material for
the next guardrail.

**Use it when:** you change prompts, models or skills; or the same review comment appears twice.

**Three moves:** keep a small golden set of cases with expected properties; run it before and after
the change; turn recurring comments into a lint rule, a doc line, or a skill fix.

**Failure mode:** endless prompt tweaking with no measurement and no memory.

**Monday action:** write five evals for your most common agent task, and one rule from last week's
review.

---

## 3.3 · The leverage layer (Session 3)

**Idea:** repeated prompts should become versioned artifacts; repeated mistakes should become
deterministic checks.

**Use it when:** you have pasted the same prompt three times, or reviewed the same mistake twice.

**Three moves:** turn the prompt into a small skill/command in the repo; enforce the non-negotiable
with a hook (block, format, run the check); review skills like code, with owners and versions.

**Failure mode:** building an internal framework nobody maintains.

**Monday action:** write one 30-line skill for a task your team repeats.

---

*Sources: the advanced cards are informed by Matt Pocock's "21,000-line feature" walkthrough
([video](https://www.youtube.com/watch?v=jVBlkOF8sHk),
[write-up](https://www.aihero.dev/watch-me-ship-a-21-000-line-feature-with-mattpocock-skills~ez95n)).*
