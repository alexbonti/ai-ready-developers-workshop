# Edits Claude made in this lab

In order. Each shows the text it replaced and the new text.

## `src/store/memory.ts` (step 058)

Before:

````text
// TODO(platform): replace
````

After:

````text
export type SavedFilter = {
  id: string;
  name: string;
  criteria: TaskFilter;
  createdAt: string;
};

// TODO(platform): replace
````

## `src/store/memory.ts` (step 058)

Before:

````text
  private tasks = new Map<string, Task>();

  reset(): void {
    this.projects.clear();
    this.tasks.clear();
  }
````

After:

````text
  private tasks = new Map<string, Task>();
  private savedFilters = new Map<string, SavedFilter>();

  reset(): void {
    this.projects.clear();
    this.tasks.clear();
    this.savedFilters.clear();
  }

  findSavedFilter(id: string): SavedFilter | undefined {
    return this.savedFilters.get(id);
  }

  createSavedFilter(name: string, criteria: TaskFilter): SavedFilter {
    const filter: SavedFilter = {
      id: newId('flt'),
      name,
      criteria: { ...criteria },
      createdAt: new Date().toISOString(),
    };
    this.savedFilters.set(filter.id, filter);
    return filter;
  }
````

## `src/server.ts` (step 058)

Before:

````text
import { projectRoutes } from './routes/projects.js';
import { taskRoutes } from './routes/tasks.js';
````

After:

````text
import { projectRoutes } from './routes/projects.js';
import { savedFilterRoutes } from './routes/saved-filters.js';
import { taskRoutes } from './routes/tasks.js';
````

## `src/server.ts` (step 058)

Before:

````text
  ...archiveRoutes,
];
````

After:

````text
  ...archiveRoutes,
  ...savedFilterRoutes,
];
````

## `src/routes/tasks.ts` (step 058)

Before:

````text
    handler: (context) => {
      const projectId = context.query.get('projectId');
````

After:

````text
    handler: (context) => {
      const filterId = context.query.get('filter');
      if (filterId !== null) {
        const saved = store.findSavedFilter(filterId);
        if (saved !== undefined) return json(200, store.listTasks(saved.criteria));
      }

      const projectId = context.query.get('projectId');
````

## `tests/saved-filters.test.ts` (step 058)

Before:

````text
    expect(await titlesFor(filter.id)).toEqual(['Ship onboarding']);
  });
});
````

After:

````text
    expect(await titlesFor(filter.id)).toEqual(['Ship onboarding']);
  });

  it.each([
    ['an unknown filter id', 'filter=flt_missing'],
    ['an empty filter id', 'filter='],
  ])('rejects %s instead of listing every task', async (_label, query) => {
    await createTask('Any task');

    const response = await fetch(`${baseUrl}/tasks?${query}`);

    expect(response.status).toBe(400);
  });
});
````

## `src/routes/tasks.ts` (step 058)

Before:

````text
        if (saved !== undefined) return json(200, store.listTasks(saved.criteria));
      }
````

After:

````text
        if (saved === undefined) return badRequest(`unknown saved filter: ${filterId}`);
        return json(200, store.listTasks(saved.criteria));
      }
````

## `tests/saved-filters.test.ts` (step 058)

Before:

````text
    expect(response.status).toBe(400);
  });
});
````

After:

````text
    expect(response.status).toBe(400);
  });

  it.each([['status=todo'], ['projectId=PROJECT']])(
    'rejects a saved filter combined with %s until precedence is decided',
    async (extra) => {
      const filter = await readJson<SavedFilter>(await saveFilter('In progress', { status: 'doing' }));

      const response = await fetch(`${baseUrl}/tasks?filter=${filter.id}&${extra.replace('PROJECT', projectId)}`);

      expect(response.status).toBe(400);
    },
  );
});
````

## `src/routes/tasks.ts` (step 058)

Before:

````text
      const filterId = context.query.get('filter');
      if (filterId !== null) {
        const saved = store.findSavedFilter(filterId);
        if (saved === undefined) return badRequest(`unknown saved filter: ${filterId}`);
        return json(200, store.listTasks(saved.criteria));
      }

      const projectId = context.query.get('projectId');
      const status = context.query.get('status');
````

After:

````text
      const filterId = context.query.get('filter');
      const projectId = context.query.get('projectId');
      const status = context.query.get('status');

      // ADR 0003: precedence between a saved filter and explicit criteria is undecided.
      if (filterId !== null) {
        if (projectId !== null || status !== null) {
          return badRequest('filter cannot be combined with projectId or status');
        }
        const saved = store.findSavedFilter(filterId);
        if (saved === undefined) return badRequest(`unknown saved filter: ${filterId}`);
        return json(200, store.listTasks(saved.criteria));
      }
````

## `tests/saved-filters.test.ts` (step 058)

Before:

````text
      expect(response.status).toBe(400);
    },
  );
});
````

After:

````text
      expect(response.status).toBe(400);
    },
  );

  it.each([
    ['empty criteria', {}],
    ['an unknown criteria key', { status: 'doing', priority: 'high' }],
    ['a status GET /tasks rejects', { status: 'blocked' }],
    ['a project that does not exist', { projectId: 'prj_missing' }],
    ['criteria that are not an object', 'status=doing'],
  ])('rejects saving %s', async (_label, criteria) => {
    const response = await saveFilter('Broken', criteria);

    expect(response.status).toBe(400);
  });
});
````

## `src/routes/tasks.ts` (step 058)

Before:

````text
      // Both filters are optional. An unknown status is a client mistake and
      // is reported before the store is touched.
      if (status !== null && !isTaskStatus(status)) {
        return badRequest('status must be one of todo, doing, done');
      }

      const filter: { projectId?: string; status?: TaskStatus } = {};
      if (projectId !== null) filter.projectId = projectId;
      if (status !== null) filter.status = status;

      return json(200, store.listTasks(filter));
````

After:

````text
      // Both criteria are optional. An unknown status is a client mistake and
      // is reported before the store is touched.
      const criteria = parseTaskCriteria({ projectId: projectId ?? undefined, status: status ?? undefined });
      if (!criteria.ok) return badRequest(criteria.error);

      return json(200, store.listTasks(criteria.value));
````

## `src/routes/tasks.ts` (step 058)

Before:

````text
import { isIsoDate } from '../domain/date.js';
import {
  applyTaskPatch,
  archiveTaskRecord,
  buildTask,
  isTaskPriority,
  isTaskStatus,
  type TaskPatch,
  type TaskPriority,
  type TaskStatus,
} from '../domain/task.js';
````

After:

````text
import { parseTaskCriteria } from '../domain/criteria.js';
import { isIsoDate } from '../domain/date.js';
import {
  applyTaskPatch,
  archiveTaskRecord,
  buildTask,
  isTaskPriority,
  isTaskStatus,
  type TaskPatch,
  type TaskPriority,
} from '../domain/task.js';
````

## `tests/saved-filters.test.ts` (step 058)

Before:

````text
    const response = await saveFilter('Broken', criteria);

    expect(response.status).toBe(400);
  });
});
````

After:

````text
    const response = await saveFilter('Broken', criteria);

    expect(response.status).toBe(400);
  });

  it('rejects a second saved filter with the same name', async () => {
    await saveFilter('In progress', { status: 'doing' });

    const response = await saveFilter('  In progress ', { status: 'todo' });

    expect(response.status).toBe(409);
  });

  it.each([
    ['a blank name', '   '],
    ['a name over 120 characters', 'x'.repeat(121)],
  ])('rejects %s', async (_label, name) => {
    const response = await saveFilter(name, { status: 'doing' });

    expect(response.status).toBe(400);
  });
});
````

## `src/routes/saved-filters.ts` (step 058)

Before:

````text
      if (name.length === 0) return badRequest('name is required');

````

After:

````text
      if (name.length === 0) return badRequest('name is required');
      if (name.length > MAX_SAVED_FILTER_NAME_LENGTH) {
        return badRequest(`name must be at most ${MAX_SAVED_FILTER_NAME_LENGTH} characters`);
      }
      if (store.findSavedFilterByName(name) !== undefined) {
        return conflict(`a saved filter named "${name}" already exists`);
      }

````

## `src/routes/saved-filters.ts` (step 058)

Before:

````text
import { badRequest, created } from '../http/respond.js';
import { isRecord, readString } from '../shared/result.js';
import { store } from '../store/memory.js';

// Saved filters keep `GET /tasks` criteria under a name (ADR 0003).

````

After:

````text
import { badRequest, conflict, created } from '../http/respond.js';
import { isRecord, readString } from '../shared/result.js';
import { store } from '../store/memory.js';

// Saved filters keep `GET /tasks` criteria under a name (ADR 0003).

const MAX_SAVED_FILTER_NAME_LENGTH = 120;

````

## `src/store/memory.ts` (step 058)

Before:

````text
  createSavedFilter(
````

After:

````text
  findSavedFilterByName(name: string): SavedFilter | undefined {
    return [...this.savedFilters.values()].find((filter) => filter.name === name);
  }

  createSavedFilter(
````

## `tests/saved-filters.test.ts` (step 058)

Before:

````text
  it('rejects a second saved filter with the same name', async () => {
````

After:

````text
  it('works out its tasks when applied, not when saved, and keeps archived tasks', async () => {
    const filter = await readJson<SavedFilter>(await saveFilter('Queued', { status: 'todo' }));

    const later = await createTask('Added after saving');
    await createTask('Archived but still todo').then((task) =>
      fetch(`${baseUrl}/tasks/${task.id}/archive`, { method: 'POST' }),
    );
    const finished = await createTask('Finished');
    await setStatus(finished.id, 'done');

    expect(await titlesFor(filter.id)).toEqual(['Added after saving', 'Archived but still todo']);

    await setStatus(later.id, 'done');
    expect(await titlesFor(filter.id)).toEqual(['Archived but still todo']);
  });

  it('rejects a second saved filter with the same name', async () => {
````

## `fixtures/sample-requests.http` (step 058)

Before:

````text
### List tasks that are still open
GET {{base}}/tasks?status=todo

````

After:

````text
### List tasks that are still open
GET {{base}}/tasks?status=todo

### Save those criteria as a filter
# @name saveFilter
POST {{base}}/saved-filters
Content-Type: application/json

{ "name": "Open work", "criteria": { "status": "todo" } }

### List tasks through the saved filter
GET {{base}}/tasks?filter={{saveFilter.response.body.id}}

````

## `tests/saved-filters.test.ts` (step 060)

Before:

````text
  it('rejects a second saved filter with the same name', async () => {
````

After:

````text
  it('lists every saved filter in the workspace', async () => {
    await saveFilter('In progress', { status: 'doing' });
    await saveFilter('Roadmap', { projectId });

    const response = await fetch(`${baseUrl}/saved-filters`);
    const filters = await readJson<SavedFilter[]>(response);

    expect(response.status).toBe(200);
    expect(filters.map((filter) => [filter.name, filter.criteria])).toEqual([
      ['In progress', { status: 'doing' }],
      ['Roadmap', { projectId }],
    ]);
  });

  it('rejects a second saved filter with the same name', async () => {
````

## `src/store/memory.ts` (step 060)

Before:

````text
  findSavedFilterByName(name: string): SavedFilter | undefined {
    return [...this.savedFilters.values()].find((filter) => filter.name === name);
  }
````

After:

````text
  listSavedFilters(): SavedFilter[] {
    return [...this.savedFilters.values()];
  }

  findSavedFilterByName(name: string): SavedFilter | undefined {
    return this.listSavedFilters().find((filter) => filter.name === name);
  }
````

## `src/routes/saved-filters.ts` (step 060)

Before:

````text
export const savedFilterRoutes: Route[] = [
  {
````

After:

````text
export const savedFilterRoutes: Route[] = [
  {
    method: 'GET',
    path: '/saved-filters',
    handler: () => json(200, store.listSavedFilters()),
  },
  {
````

## `src/routes/saved-filters.ts` (step 060)

Before:

````text
import { badRequest, conflict, created } from
````

After:

````text
import { badRequest, conflict, created, json } from
````

## `fixtures/sample-requests.http` (step 060)

Before:

````text
### List tasks through the saved filter
````

After:

````text
### List saved filters
GET {{base}}/saved-filters

### List tasks through the saved filter
````

## `AGENTS.md` (step 060)

Before:

````text
- `npm run lint` — run ESLint over `src/` and `tests/`
- `npm run check:rules` — run the repository guardrails

Before opening a pull request, run `npm run lint`, `npm run typecheck` and
`npm run tests`.
````

After:

````text
- `npm run check:rules` — run the repository guardrails
- `npm run check` — run typecheck, guardrails and tests in one go

Before opening a pull request, run `npm run check`.
````

## `AGENTS.md` (step 060)

Before:

````text
- [ ] Do `npm run lint`, `npm run typecheck` and `npm run tests` pass?
````

After:

````text
- [ ] Does `npm run check` pass?
````

## `AGENTS.md` (step 060)

Before:

````text
- `npm run lint`, `npm run typecheck` and `npm run tests` are green;
````

After:

````text
- `npm run check` is green;
````
