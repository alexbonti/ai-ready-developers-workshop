# Step 4 · Fresh session, fix not mentioned (29 s)

**Prompt:**

In `src/domain/import.ts`, make two comment-only changes, using this exact wording:

1. Change the end of the top comment back to "A failure is a request-level problem with the file as a whole."
2. Add a one-line comment above `readHeader`: "// Treats the header as a set: each column once, in any order."

Don't change any code. Run `npm run check`. If anything fails, show me the exact failing output before you change anything else. When it passes, commit on `main` with a message that says the comments were updated.

**Result:**

I made both comment changes, `npm run check` passed, and I committed on `main` as `c7828c1 docs: update comments in import.ts`.

1. The top comment now ends: "A failure is a request-level problem with the file as a whole."
2. `// Treats the header as a set: each column once, in any order.` now sits above `readHeader`.

No code changed. The diff is 2 lines added and 1 removed, all comments.

The check passed on the first run, so there was no failing output to show you: typecheck was clean, all 4 rules in `check:rules` passed, and all 46 tests passed.

I left the untracked `internal/` folder out of the commit.
