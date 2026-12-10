# Step 1: before

Step 021 of the run · shell command · exit 0

## Command

```bash
wc -l AGENTS.md; grep -nE 'npm run|SQLite|lint|never edit' AGENTS.md | head
```

## Output

```text
114 AGENTS.md
23:- `npm run dev` — start the API with file watching on port 4310
26:- `npm run typecheck` — run the TypeScript compiler with `--noEmit`
27:- `npm run lint` — run ESLint over `src/` and `tests/`
28:- `npm run check:rules` — run the repository guardrails
30:Before opening a pull request, run `npm run lint`, `npm run typecheck` and
31:`npm run tests`.
62:- [ ] Do `npm run lint`, `npm run typecheck` and `npm run tests` pass?
100:- `npm run lint`, `npm run typecheck` and `npm run tests` are green;
```
