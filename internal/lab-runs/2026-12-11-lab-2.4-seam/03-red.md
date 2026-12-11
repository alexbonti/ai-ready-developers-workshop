# 03-red

```text
[tool] Bash {"command": "npx vitest run tests/saved-filters.test.ts", "description": "Run saved-filter test (expect red)"}
[tool error] Exit code 1

[1m[46m RUN [49m[22m [36mv3.2.7 [39m[90m<taskflow>[39m

 [31m❯[39m tests/saved-filters.test.ts [2m([22m[2m1 te
Here's the red: the slice 1 test fails.

```
FAIL tests/saved-filters.test.ts > saved filters applied through GET /tasks
     > returns only the tasks matching a saved status filter
AssertionError: expected [ 'Still queued', 'In progress item' ] to deeply equal [ 'In progress item' ]

- Expected
+ Received
  [
+   "Still queued",
    "In progress item",
  ]

 ❯ tests/saved-filters.test.ts:85:45
 Tests  1 failed (1)
```

The status check on line 84 passed, so the failure is on the result itself. `GET /tasks` returned 200 with both tasks: it ignores `?filter=` and lists everything. There's also no `POST /filters` route yet, so the saved filter's id comes back `undefined` and the request is really `?filter=undefined`. Either way the test fails because filtering doesn't happen, not because of a typo or a broken setup step.

Next is green, with only enough code to pass this one test:
- a saved-filter record with save and find methods in `src/store/memory.ts`, cleared by `reset()`;
- `POST /filters` in a new `src/routes/filters.ts`, added to the route list in `src/server.ts`;
- `GET /tasks` looking up `?filter=<id>` and applying the saved criteria.

Say go and I'll write it and run the test again.
[result] 13244 ms error= False session c4c1ea95-794e-4499-9386-b6c0e54974fa
```
