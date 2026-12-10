import { isTaskStatus } from '../domain/task.js';
import type { Route } from '../http/router.js';
import { badRequest, created } from '../http/respond.js';
import { isRecord, readString } from '../shared/result.js';
import { store, type TaskFilter } from '../store/memory.js';

// Saved filter routes. A saved filter belongs to the workspace and stores the
// same criteria `GET /tasks` accepts (ADR 0003). Running one happens through
// `GET /tasks?filter=<id>` in src/routes/tasks.ts.

export const savedFilterRoutes: Route[] = [
  {
    method: 'POST',
    path: '/saved-filters',
    handler: (context) => {
      if (!isRecord(context.body)) return badRequest('request body must be a JSON object');

      const name = readString(context.body, 'name') ?? '';
      if (name.trim().length === 0) return badRequest('name is required');

      const rawCriteria = context.body.criteria;
      if (!isRecord(rawCriteria)) return badRequest('criteria must be a JSON object');

      const criteria: TaskFilter = {};
      const projectId = readString(rawCriteria, 'projectId');
      if (projectId !== null) criteria.projectId = projectId;
      const status = readString(rawCriteria, 'status');
      if (status !== null && !isTaskStatus(status)) {
        return badRequest('status must be one of todo, doing, done');
      }
      if (status !== null) criteria.status = status;

      return created(store.createSavedFilter({ name: name.trim(), criteria }));
    },
  },
];
