# Edits Claude made in this lab

In order. Each shows the text it replaced and the new text.

## `tests/tasks.test.ts` (step 006)

Before:

````text
  it('updates a task', async () => {
````

After:

````text
  it('searches tasks by title, ignoring case', async () => {
    await createTask({ projectId, title: 'Write Release notes' });
    await createTask({ projectId, title: 'Triage inbox' });

    const response = await fetch(`${baseUrl}/tasks?q=${encodeURIComponent('release')}`);
    const tasks = await readJson<Task[]>(response);

    expect(response.status).toBe(200);
    expect(tasks).toHaveLength(1);
    expect(tasks[0]?.title).toBe('Write Release notes');
  });

  it('combines search with the status filter', async () => {
    const created = await createTask({ projectId, title: 'Fix login bug' });
    const task = await readJson<Task>(created);
    await createTask({ projectId, title: 'Fix signup bug' });

    await fetch(`${baseUrl}/tasks/${task.id}`, {
      method: 'PATCH',
      headers: jsonHeaders,
      body: JSON.stringify({ status: 'doing' }),
    });

    const response = await fetch(`${baseUrl}/tasks?q=bug&status=doing`);
    const tasks = await readJson<Task[]>(response);

    expect(tasks).toHaveLength(1);
    expect(tasks[0]?.id).toBe(task.id);
  });

  it('returns every task when the search is blank', async () => {
    await createTask({ projectId, title: 'First' });
    await createTask({ projectId, title: 'Second' });

    const response = await fetch(`${baseUrl}/tasks?q=%20%20`);
    const tasks = await readJson<Task[]>(response);

    expect(response.status).toBe(200);
    expect(tasks).toHaveLength(2);
  });

  it('rejects a search longer than a title can be', async () => {
    const response = await fetch(`${baseUrl}/tasks?q=${'x'.repeat(121)}`);

    expect(response.status).toBe(400);
  });

  it('updates a task', async () => {
````

## `tests/tasks.test.ts` (step 006)

Before:

````text
    const task = await readJson<Task>(created);
    await createTask({ projectId, title: 'Fix signup bug' });

    await fetch(`${baseUrl}/tasks/${task.id}`, {
      method: 'PATCH',
      headers: jsonHeaders,
      body: JSON.stringify({ status: 'doing' }),
    });
````

After:

````text
    const task = await readJson<Task>(created);
    await createTask({ projectId, title: 'Fix signup bug' });
    const otherCreated = await createTask({ projectId, title: 'Write onboarding docs' });
    const other = await readJson<Task>(otherCreated);

    for (const id of [task.id, other.id]) {
      await fetch(`${baseUrl}/tasks/${id}`, {
        method: 'PATCH',
        headers: jsonHeaders,
        body: JSON.stringify({ status: 'doing' }),
      });
    }
````

## `src/store/memory.ts` (step 006)

Before:

````text
  status?: TaskStatus;
};
````

After:

````text
  status?: TaskStatus;
  titleContains?: string;
};
````

## `src/store/memory.ts` (step 006)

Before:

````text
  listTasks(filter: TaskFilter = {}): Task[] {
    return [...this.tasks.values()].filter((task) => {
      if (filter.projectId !== undefined && task.projectId !== filter.projectId) return false;
      if (filter.status !== undefined && task.status !== filter.status) return false;
````

After:

````text
  listTasks(filter: TaskFilter = {}): Task[] {
    const needle = filter.titleContains?.toLowerCase();
    return [...this.tasks.values()].filter((task) => {
      if (filter.projectId !== undefined && task.projectId !== filter.projectId) return false;
      if (filter.status !== undefined && task.status !== filter.status) return false;
      if (needle !== undefined && !task.title.toLowerCase().includes(needle)) return false;
````

## `src/routes/tasks.ts` (step 006)

Before:

````text
      const status = context.query.get('status');

      // Both filters are optional. An unknown status is a client mistake and
      // is reported before the store is touched.
      if (status !== null && !isTaskStatus(status)) {
        return badRequest('status must be one of todo, doing, done');
      }

      const filter: { projectId?: string; status?: TaskStatus } = {};
      if (projectId !== null) filter.projectId = projectId;
      if (status !== null) filter.status = status;
````

After:

````text
      const status = context.query.get('status');
      // `q` is a case-insensitive substring match on the title; blank means no search.
      const search = context.query.get('q')?.trim() ?? '';

      // All filters are optional. An unknown status is a client mistake and
      // is reported before the store is touched.
      if (status !== null && !isTaskStatus(status)) {
        return badRequest('status must be one of todo, doing, done');
      }
      if (search.length > MAX_TITLE_LENGTH) {
        return badRequest(`q must be at most ${MAX_TITLE_LENGTH} characters`);
      }

      const filter: TaskFilter = {};
      if (projectId !== null) filter.projectId = projectId;
      if (status !== null) filter.status = status;
      if (search.length > 0) filter.titleContains = search;
````

## `src/routes/tasks.ts` (step 006)

Before:

````text
  type TaskPriority,
  type TaskStatus,
} from '../domain/task.js';
````

After:

````text
  type TaskPriority,
} from '../domain/task.js';
````

## `src/routes/tasks.ts` (step 006)

Before:

````text
import { store } from '../store/memory.js';
````

After:

````text
import { store, type TaskFilter } from '../store/memory.js';
````

## `fixtures/sample-requests.http` (step 006)

Before:

````text
GET {{base}}/tasks?status=todo

````

After:

````text
GET {{base}}/tasks?status=todo

### Search task titles (case-insensitive, combines with the filters above)
GET {{base}}/tasks?q=release

````
