# Lab 1.3 · Prune AGENTS.md

**6 min · pairs · swap who types at 3:00**

## What and why

`AGENTS.md` is the file Claude reads at the start of every session, and it trusts every line. This
repo's file is too long, and some of it is wrong. You'll cut it to 80 lines or fewer and keep only
what's accurate.

## Steps

1. **Check the length.**

   ```bash
   wc -l AGENTS.md        # shows 114
   ```

2. **Check every command in it.** Run each one, or look for it under `"scripts"` in
   `package.json`. A command that doesn't exist fails with `Missing script`. Mark those.

3. **Ask Claude for traps.** In `claude`, type:

   ```text
   Read AGENTS.md, package.json, scripts/check-rules.mjs and the files in docs/adr/.
   List the traps a new developer would fall into. Don't edit anything yet.
   ```

   Keep only the traps you can see for yourself in those files.

4. **Rewrite it with five sections.** Claude can draft it; you read every line.

   | Section | Keep | Remove |
   |---|---|---|
   | Commands | Commands that really run, like `npm test` | Commands that don't exist |
   | Folder map | Which folder holds what | A description of every file |
   | Team rules | Rules you'd point out in a code review | Vague advice like "write clean code" |
   | Traps | Mistakes that cost an hour | Long stories about past bugs |
   | Hard limits | No secrets, no new packages | Rules nobody enforces |

5. **Check it again.**

   ```bash
   wc -l AGENTS.md        # 80 or less
   npm run check          # all rules pass, 24 tests pass
   ```

   Too long? Delete the least useful line. Never delete a command that works.

## Done when

- [ ] 80 lines or fewer.
- [ ] Every command in it runs.
- [ ] It has three traps you checked yourself.
- [ ] No line would be just as true in any other repo.

## Stuck?

Ask of each line: *"Would this be true in any repo?"* If yes, cut it.
