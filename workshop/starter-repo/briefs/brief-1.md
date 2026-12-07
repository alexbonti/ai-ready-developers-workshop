# Sort the task list

When I open a project I see tasks in the order they were created. That is fine
for a short list, but once there are fifty open tasks I end up scanning the
whole board looking for the two that actually matter this week.

I would like the API to return the list already sorted when I ask for it:

- `GET /tasks?sort=priority` should put high-priority tasks first, then normal,
  then low.
- `GET /tasks?sort=dueDate` should put the soonest due dates first. Tasks
  without a due date should come last, not first.
- With no `sort` parameter the order should stay exactly as it is today, so
  existing clients do not change behaviour.
- A `sort` value we do not recognise should come back as a 400 with the same
  error shape the rest of the API uses.
- Sorting has to work together with the existing `projectId` and `status`
  filters.

Please cover the ordering with tests, including the case where two tasks share
the same priority, and check that the existing test suite still passes.
