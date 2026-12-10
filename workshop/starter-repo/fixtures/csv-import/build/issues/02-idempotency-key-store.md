# 02: The store remembers Idempotency keys

**What to build:** the in-memory store gets one more map, from Idempotency key to its recorded import (`projectId`, `csv`, and the stored response: status and body), with a lookup method and a record method. `reset()` clears it like the other maps. Nothing calls it yet: ticket 03 uses it for Replays. This ticket touches only the store and its own test file.

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] Looking up a key that was never recorded returns nothing.
- [ ] After recording a key, looking it up returns the same `projectId`, `csv` and stored response.
- [ ] `reset()` clears recorded keys.
- [ ] The tests live in a new `tests/store.test.ts` and call the store directly.
- [ ] `npm run check` passes.
