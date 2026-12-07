# Retro prompt

Run this after a chunk of agent-assisted work (a feature, a spike, a week). Paste it into a fresh
session with access to the repo and, if you have them, the session transcripts and review comments.

```
You are running a retrospective on agent-assisted work. Be specific and evidence-based. Do not
praise and do not soften.

INPUTS
- Review comments: <paste or path>
- Session transcripts: <path or "not available">
- The diff/PR: <link or path>
- The spec/tickets: <link or path>

PRODUCE
1. WHAT HAPPENED
   3–5 bullets: what was built, in how many sessions, with what rework.

2. PATTERNS IN MY REVIEW COMMENTS
   Cluster every comment by root cause. For each cluster: count, one example, and the rule that was
   missing. Separate "my taste" from "a rule that should exist".

3. WHERE THE AGENT WASTED EFFORT
   Missing context, wrong-sized tickets, context bloat, re-done work, ambiguous acceptance criteria.
   Quote the evidence.

4. ROOT CAUSES
   For each pattern, name the environment problem: missing doc, missing test, missing lint rule,
   missing skill, bad ticket shape, unclear term.

5. RATCHETS (the output that matters)
   Propose concrete, deterministic changes:
   - lint/check rule (+ the exact condition)
   - doc line to add to AGENTS.md / GLOSSARY.md / ADR
   - skill or command fix
   - ticket-template change
   Mark each: now / next / not worth it.

6. THREE ACTIONS FOR NEXT TIME
   One process, one tooling, one documentation. Each with an owner and a date.
```

## Rules for the human

- Do not ask for a summary of the work; you were there. Ask for causes.
- If the agent proposes a rule, ask "could this be checked by a machine?" If yes, write the check.
- Keep the output under one page. A retro that produces ten actions produces zero.
- Re-run this prompt next month and compare the clusters. Fewer repeats means it is working.

## Signals worth tracking

| Signal | Where it comes from | Healthy direction |
|---|---|---|
| Rework rate | re-opened tickets / PRs | down |
| Review comments per PR | PR threads | down, and fewer "taste" comments |
| Escaped defects | bugs found after merge | down |
| Time to merge | PR timestamps | down |
| Context resets per feature | session count | down, without more rework |
