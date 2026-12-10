# Step 3–4 · Place one suggestion, make it, commit on main (39 s)

**Prompt:** the five questions, then: make the change, run npm run check, commit on main.

I picked the `check:rules` false positive, and it stopped at **question 2: an automated check can catch it**. The check itself was what misfired, so the fix went into `scripts/check-rules.mjs`. It's committed on `main` as `fec73c7`.

- **What went wrong:** rule 2, which bans `as` type assertions, also scanned comment lines. So a plain comment ("the file as a whole") failed the check with no assertion anywhere, and I spent a cycle rewording a comment that was fine.
- **The change:** rule 2 now skips lines that are entirely comments, using the same test the comment-ratio rule already uses. Code lines are still checked, including code with a comment after it.
- **How I checked it:** I temporarily put the original comment back and added a real cast, `1 as unknown as number`, to `src/domain/import.ts`. Rule 2 flagged only the cast. I then removed both, and `npm run check` passed: typecheck, all four rules, and 46 tests.
- **Not covered:** that two-way check was done by hand. Nothing in the repo tests `check-rules.mjs` itself, so a later change to rule 2 could bring the false positive back without anything failing.

The commit contains only `scripts/check-rules.mjs`. I left `stash@{0}`, the `csv-import` branch and `internal/` alone.
