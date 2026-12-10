import { CRITERIA_KEYS, parseTaskCriteria } from '../domain/criteria.js';
import type { Route } from '../http/router.js';
import { badRequest, conflict, created, json } from '../http/respond.js';
import { isRecord, readString } from '../shared/result.js';
import { store } from '../store/memory.js';

// Saved filters keep `GET /tasks` criteria under a name (ADR 0003).

const MAX_SAVED_FILTER_NAME_LENGTH = 120;

export const savedFilterRoutes: Route[] = [
  {
    method: 'GET',
    path: '/saved-filters',
    handler: () => json(200, store.listSavedFilters()),
  },
  {
    method: 'POST',
    path: '/saved-filters',
    handler: (context) => {
      if (!isRecord(context.body)) return badRequest('request body must be a JSON object');

      const name = (readString(context.body, 'name') ?? '').trim();
      if (name.length === 0) return badRequest('name is required');
      if (name.length > MAX_SAVED_FILTER_NAME_LENGTH) {
        return badRequest(`name must be at most ${MAX_SAVED_FILTER_NAME_LENGTH} characters`);
      }
      if (store.findSavedFilterByName(name) !== undefined) {
        return conflict(`a saved filter named "${name}" already exists`);
      }

      const rawCriteria = context.body.criteria;
      if (!isRecord(rawCriteria)) return badRequest('criteria must be a JSON object');

      const keys = Object.keys(rawCriteria);
      if (keys.length === 0) return badRequest('criteria must not be empty');
      const unknownKey = keys.find((key) => !CRITERIA_KEYS.includes(key));
      if (unknownKey !== undefined) return badRequest(`unknown criteria key: ${unknownKey}`);

      const criteria = parseTaskCriteria(rawCriteria);
      if (!criteria.ok) return badRequest(criteria.error);
      const { projectId } = criteria.value;
      if (projectId !== undefined && store.findProject(projectId) === undefined) {
        return badRequest(`unknown project: ${projectId}`);
      }

      return created(store.createSavedFilter(name, criteria.value));
    },
  },
];
