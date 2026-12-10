# Step 4 (measure): what does the plan still decide for you? (same session)

Step 011 of the run · Claude prompt · exit 0

## Prompt

```text
List every decision in your plan that my request did not specify. One line each. Don't change anything.
```

## What Claude did and said

```text
Decisions in my plan that your request didn't specify:

1. Archived tasks are left out only when `q` is given, and `GET /tasks` without `q` still returns them.
2. "Archived" means `archivedAt !== null`.
3. A request without `q` behaves exactly as it does today.
4. "Blank" means whitespace-only according to JavaScript's `String.trim()`.
5. A non-blank `q` is matched as sent, without trimming.
6. Case-insensitive means comparing `toLowerCase()` on both sides, not locale-aware or Unicode case folding.
7. `q` is a plain substring, with no wildcards, regex or accent folding.
8. No maximum length on `q`.
9. If `q` is repeated, only the first value is used, because that's what `query.get` returns.
10. A search with no matches returns 200 with `[]`.
11. The 400 message is `q must not be empty`.
12. The 400 code is `bad_request`, reusing the existing `badRequest` helper.
13. The `q` check sits next to the `status` check, which sets which error wins if both are invalid.
14. The search filter runs in the route after `store.listTasks`, and the store and `TaskFilter` stay unchanged.
15. "Current order" means the store's insertion order.
16. The new tests go in the existing `describe('tasks')` block and reuse its helpers.
17. The test data (titles, `q=port`, three tasks for the order test) is my choice.
18. "Title only" is proven with `q=todo` against tasks whose status is `todo`.
19. The error-shape tests check `error.code` and that `message` is a string, not the exact message text.
20. Comments stay short to keep `check:rules` under its 15% comment limit.
21. `fixtures/sample-requests.http` counts as a doc, so it's skipped even though `AGENTS.md` asks for it.
22. No ADR or README update, even though `AGENTS.md`'s definition of done expects one.
23. Lint is skipped because the `npm run lint` script doesn't exist, so `npm run check` is the only verification.

--- turn: 14 s, 1 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 0
```

Full transcript (stream-json): `transcripts/011.jsonl.gz`
