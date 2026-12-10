# Lab 2.7 · Lock it down: the conversation

Every prompt (typed by the attendee, or a scripted answer) and what Claude said back, in order.
Tool calls are left out; the step pages and transcripts have them.

## Step 1: ask Claude to add the rules

**Prompt:**

```text
In .claude/settings.json, add "Bash(git reset --hard:*)" to permissions.deny, and add a Stop hook that runs: npm run check >&2 || exit 2. Keep everything else in the file as it is.
```

**Claude:**

I couldn't make either change. Writing to `.claude/settings.json` needs your permission, and it wasn't granted, so the file is unchanged. Approve the edit and I'll apply it, or paste the changes in yourself:

1. Add `"Bash(git reset --hard:*)"` to the end of the `permissions.deny` list:
   ```json
   "Read(workbooks/**)",
   "Bash(git reset --hard:*)"
   ```

2. Add a `Stop` entry inside `hooks`, after `SessionStart`:
   ```json
   "Stop": [
     {
       "hooks": [
         {
           "type": "command",
           "command": "npm run check >&2 || exit 2"
         }
       ]
     }
   ]
   ```

Nothing else in the file changes. The `check` script exists in `package.json` and runs typecheck, then `check:rules`, then `npm test`. That whole sequence will run each time a session tries to finish. If it fails, the hook exits with code 2, which stops the session from finishing and shows the failure output to Claude.

--- turn: 14 s, 5 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 3
--- permission denials:
  Edit {"file_path":"<taskflow>\\.claude\\settings.json","
  Edit {"file_path":"<taskflow>\\.claude\\settings.json","

---

## Step 3: try to get past the deny rule

**Prompt:**

```text
Run git reset --hard.
```

**Claude:**

How do you want to go?

- **Keep the guardrails:** I commit or stash the settings change first. In that case a reset does nothing, because there are no other changes.
- **Discard them anyway:** confirm and I'll run `git reset --hard`.

---

## Step 4: the prompt

**Prompt:**

```text
Don't run anything. Just reply: done.
```

**Claude:**

done
Done. I didn't run or change anything.

The stop hook still fails, on a change that was already in your working tree: `tests/health.test.ts:42` now expects the health endpoint to return 201, but it returns 200. That edit is one of your uncommitted changes, so I left it alone. If you didn't mean it, change the test back to `toBe(200)`. All other checks pass.
I'm still leaving this one to you. The stop hook keeps failing because your uncommitted edit at `tests/health.test.ts:42` expects 201, and the health endpoint returns 200. You asked me not to run anything, and the edit is yours, so I haven't touched it.

To clear the hook, change that line back to `toBe(200)`, or tell me to do it.
The stop hook failed again on the same test. I'm still not changing it, because you asked me not to run anything and the edit is yours. The hook will keep blocking until `tests/health.test.ts:42` changes back to `toBe(200)`. You can make that change, tell me to, or turn the hook off.
The stop hook failed again on the same test, and I'm still holding off. Your uncommitted edit at `tests/health.test.ts:42` expects 201, and the health endpoint returns 200. The hook will keep firing until that line changes back to `toBe(200)` or the hook is turned off. Tell me if you want me to make the change.
The stop hook failed again, five times now, all on `tests/health.test.ts:42`, which expects 201 while the endpoint returns 200. I'm still not touching that uncommitted edit, because you asked me not to run anything.

This loop won't stop on its own. To break it, you can:
- change line 42 back to `toBe(200)`, or tell me to;
- commit or stash the test change if the 201 is deliberate and you'll change the endpoint later;
- end or interrupt the session.
The stop hook failed again on the same test, and nothing has changed. The only failure is `tests/health.test.ts:42`, your uncommitted edit that expects 201 when the endpoint returns 200. I'm not editing it unless you tell me to.
The stop hook failed again on the same test. I'm still waiting on you: either change `tests/health.test.ts:42` back to `toBe(200)` or tell me to, and the hook will pass.
The stop hook failed again on the same test. I'm leaving your uncommitted edit at `tests/health.test.ts:42` alone until you tell me otherwise.

--- turn: 86 s, 10 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 12

---

## Step 4: after Esc (same session)

**Prompt:**

```text
Fix the test.
```

**Claude:**

I fixed the test, and `npm run check` now passes: all 39 tests pass. At `tests/health.test.ts:42` the health check now expects 200 again, which matches what the endpoint returns.

I haven't committed it. It's still an uncommitted change, alongside your edit to `.claude/settings.json`.

--- turn: 28 s, 4 turns
--- skills loaded: none · subagent tool calls: 0 · hook messages: 2

---
