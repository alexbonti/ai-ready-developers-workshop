# Concept cards

Nine cards, one per concept. Print 2-up, cut, and hand one set per pair at the start of each session.
Each card is the whole concept in one screen: the idea, when to reach for it, three moves, the
failure mode, and the Monday action.

The three rules: **you own the review; small diffs; verify, don't trust.**

---

## 1.1 · A prompt is a spec, not a wish (Session 1)

**Idea:** a vague prompt still gets working code, plus a dozen product decisions nobody asked you
about. Every gap in the prompt is a decision the agent makes for you.

**Use it when:** any change bigger than a one-line fix, and always when you catch yourself writing
"make it better".

**Three moves:** goal and the *why*; context, constraints and an example; a definition of done that a
command can check. Ask for the plan before any edit. To find the gaps, ask: "List every decision you
made that my request did not specify."

**Failure mode:** green tests on a feature that behaves the way the agent chose, not the way you
would have.

**Monday action:** rewrite your next prompt with the five-part template in `prompt-template.md`.

---

## 1.2 · Skills over prompts (Session 1)

**Idea:** a prompt you keep retyping is a skill waiting to be written. A skill is a short file Claude
loads by itself when the task matches its description.

**Use it when:** you have typed the same instruction three times, or the agent keeps skipping the
same step (asking first, testing first, reproducing first).

**Three moves:** write the description as "Use when …" in your own words; keep the body to steps and
a stop condition; test it from a fresh session without naming it.

**Failure mode:** installing a whole stack on day one and not knowing which skill fired or why. No
collection is best; grow your kit one skill at a time and delete what you do not use.

**Monday action:** write one skill from `skill-template.md` for the prompt you retype most.

---

## 1.3 · Context is a budget, not a capacity (Session 1)

**Idea:** the model is sharpest early in the window. As it fills, it loses earlier decisions, reasons
less well, and every turn costs more because the whole context is re-sent.

**Use it when:** a session is getting long, or you are about to paste a lot of files or logs.

**Three moves:** finish a piece of work inside roughly 150–200k tokens, then start fresh or hand off;
keep the agent file and memory short and true (decisions, not state); send wide searches and heavy
reading to subagents so only conclusions come back.

**Failure mode:** one marathon session that drifts, forgets what it agreed, and gets expensive.

**Monday action:** watch the context % on your next task and note where you started a fresh session.

---

## 2.1 · Measure, never read (Session 2)

**Idea:** if a command can answer it, never take it from prose: not a handoff, a memory file or a
ticket comment. Each claim was true when written; then the world moved.

**Use it when:** starting a session, resuming work, or reading any note that describes state.

**Three moves:** run a probe at session start (dirty files, branches, stashes, services); make the
probe say what it could not check; when writing a note, write the command instead of the answer.

**Failure mode:** trusting the obvious one-liner. `git log @{u}..HEAD` only sees the checked-out
branch; `git branch -r --contains <sha>` is the honest check.

**Monday action:** add a `SessionStart` probe to one real repo.

---

## 2.2 · Grill the plan, pin the language (Session 2)

**Idea:** most bad output is an unresolved decision. Resolve decisions before code, and fix the words
so the model stops inventing synonyms.

**Use it when:** a request is ambiguous, or the same thing has three names in the codebase.

**Three moves:** grill one question at a time (Claude looks facts up, asks you only for decisions);
put new terms in a glossary and real decisions in ADRs; cut the spec into tickets that each fit one
session.

**Failure mode:** the model makes product decisions silently, in code.

**Monday action:** grill your next feature before any code and keep the spec.

---

## 2.3 · Prove it (Session 2)

**Idea:** a green suite proves nothing on its own. "Tested" means you broke the code and a test went
red.

**Use it when:** before you accept "done", and before you start debugging.

**Three moves:** agree the seams before tests and build one vertical slice per red → green cycle; for
bugs, no theory until one command goes red; mutate a guard and check a test catches it. Rules that
matter go in settings and hooks, not prose.

**Failure mode:** tests that check the recorded value instead of the real one, and survive every
mutant.

**Monday action:** mutate one function in your repo and count the survivors.

---

## 3.1 · Work bigger than one session (Session 3)

**Idea:** a context window is a hard budget, so plan large work as a map of decision tickets, each
small enough for one session.

**Use it when:** a feature will not fit in one session, or a session is getting heavy.

**Three moves:** one map file (destination, decisions linked to tickets, fog, out of scope); work the
frontier, one ticket per session; hand off with links, not copies.

**Failure mode:** starting to code halfway through planning, so half-made decisions get made by the
model.

**Monday action:** map one feature with `map-template.md`.

---

## 3.2 · Parallel and unattended (Session 3)

**Idea:** more than one agent works only when each has its own files, its own done-contract, and a
human review at the end.

**Use it when:** you have independent tickets, or work that can run overnight.

**Three moves:** a git worktree per task; independent work to a side session, results you need now to
a subagent; overnight runs commit locally, never push, and get reviewed in the morning.

**Failure mode:** two agents editing the same file, or an unattended run that pushed.

**Monday action:** run two tickets in parallel worktrees and merge them in order.

---

## 3.3 · Memory that compounds (Session 3)

**Idea:** what you learn should make the next feature cheaper. Short facts go in memory; longer
reasoning goes in a vault; repeated mechanics become a skill plus a hook.

**Use it when:** you correct the agent the same way twice, or a trap costs you an afternoon.

**Three moves:** write each trap with *Why* and *How to apply*; keep runbooks, decisions and handoffs
in a plain-Markdown vault outside the repos; enforce the mechanical part of a skill with a hook.

**Failure mode:** memory used as a status board, full of state that went stale.

**Monday action:** write the three traps you hit this month, with Why and How to apply.
