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
import type { Route } from '../http/router.js';
import { badRequest, created, json, noContent, notFound } from '../http/respond.js';
import { isRecord, readString } from '../shared/result.js';
import { store } from '../store/memory.js';

// Task routes.
//
// Every handler works the same way: look the record up (if the route has an
// id), validate the incoming payload, then write a single response. Query
// filters come from `context.query`; JSON payloads come from `context.body`.
// Lookups always go through the store, so the route table holds no state of
// its own.
//
// The array below is exported so src/server.ts can compose it with the
// project and archive route tables. Order matters only for readability: the
// matcher walks the table from top to bottom and takes the first hit.

const MAX_TITLE_LENGTH = 120;

export const taskRoutes: Route[] = [
  {
    method: 'GET',
    path: '/tasks',
    handler: (context) => {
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

      // Both criteria are optional. An unknown status is a client mistake and
      // is reported before the store is touched.
      const criteria = parseTaskCriteria({ projectId: projectId ?? undefined, status: status ?? undefined });
      if (!criteria.ok) return badRequest(criteria.error);

      return json(200, store.listTasks(criteria.value));
    },
  },
  {
    method: 'POST',
    path: '/tasks',
    handler: (context) => {
      if (!isRecord(context.body)) return badRequest('request body must be a JSON object');

      // HACK: workaround for legacy clients
      // The first mobile release sent `project_id` instead of `projectId`.
      // Keep accepting the snake_case key until that build is retired.
      const projectId = readString(context.body, 'projectId') ?? readString(context.body, 'project_id');
      if (projectId === null) return badRequest('projectId is required');
      if (store.findProject(projectId) === undefined) {
        return badRequest(`unknown project: ${projectId}`);
      }

      const title = readString(context.body, 'title') ?? '';
      if (title.trim().length === 0) return badRequest('title is required');
      if (title.trim().length > MAX_TITLE_LENGTH) {
        return badRequest(`title must be at most ${MAX_TITLE_LENGTH} characters`);
      }

      // Priorities are optional and fall back to `normal`. Due dates are
      // optional and must be calendar days in YYYY-MM-DD form.
      const rawPriority = readString(context.body, 'priority');
      if (rawPriority !== null && !isTaskPriority(rawPriority)) {
        return badRequest('priority must be one of low, normal, high');
      }
      const priority: TaskPriority = rawPriority === null ? 'normal' : rawPriority;

      const dueDate = readString(context.body, 'dueDate');
      if (dueDate !== null && !isIsoDate(dueDate)) {
        return badRequest('dueDate must be a YYYY-MM-DD date');
      }

      return created(store.saveTask(buildTask({ projectId, title, priority, dueDate })));
    },
  },
  {
    method: 'GET',
    path: '/tasks/:id',
    handler: (context) => {
      const task = store.findTask(context.params.id ?? '');
      if (task === undefined) return notFound('task not found');
      return json(200, task);
    },
  },
  {
    method: 'PATCH',
    path: '/tasks/:id',
    handler: (context) => {
      // Only the fields present in the payload are changed. Unknown keys are
      // ignored on purpose, so newer clients can send extra metadata before
      // the API has learned about it.
      const task = store.findTask(context.params.id ?? '');
      if (task === undefined) return notFound('task not found');
      if (!isRecord(context.body)) return badRequest('request body must be a JSON object');

      const patch: TaskPatch = {};

      const title = readString(context.body, 'title');
      if (title !== null && title.trim().length === 0) return badRequest('title must not be empty');
      if (title !== null) patch.title = title;

      const status = readString(context.body, 'status');
      if (status !== null && !isTaskStatus(status)) {
        return badRequest('status must be one of todo, doing, done');
      }
      if (status !== null) patch.status = status;

      const priority = readString(context.body, 'priority');
      if (priority !== null && !isTaskPriority(priority)) {
        return badRequest('priority must be one of low, normal, high');
      }
      if (priority !== null) patch.priority = priority;

      // `dueDate: null` clears the due date; a string must be a calendar day.
      if ('dueDate' in context.body) {
        const rawDueDate = context.body.dueDate;
        if (rawDueDate === null) {
          patch.dueDate = null;
        } else if (typeof rawDueDate === 'string' && isIsoDate(rawDueDate)) {
          patch.dueDate = rawDueDate;
        } else {
          return badRequest('dueDate must be a YYYY-MM-DD date or null');
        }
      }

      return json(200, store.saveTask(applyTaskPatch(task, patch)));
    },
  },
  {
    method: 'DELETE',
    path: '/tasks/:id',
    handler: (context) => {
      // Hard delete: the record is gone once the response is sent. Callers
      // that want to keep history should use the archive route instead.
      const removed = store.deleteTask(context.params.id ?? '');
      if (!removed) return notFound('task not found');
      return noContent();
    },
  },
  {
    method: 'POST',
    path: '/tasks/:id/archive',
    handler: (context) => {
      // Archiving is a soft delete: the record stays readable, the sweep in
      // src/routes/archive.ts owns the bulk case.
      const task = store.findTask(context.params.id ?? '');
      if (task === undefined) return notFound('task not found');
      return json(200, store.saveTask(archiveTaskRecord(task)));
    },
  },
];
