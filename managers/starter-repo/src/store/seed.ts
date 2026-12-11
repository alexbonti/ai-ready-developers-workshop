import { localDay } from '../domain/date.js';
import { applyTaskPatch, archiveTaskRecord, buildTask, type TaskPriority, type TaskStatus } from '../domain/task.js';
import { store } from './memory.js';

// Demo data for `npm run dev` and `npm start`: three projects and their tasks,
// with due dates relative to today so the board always looks current. Tests
// never load it; they start from an empty store.

type SeedTask = {
  title: string;
  status: TaskStatus;
  priority: TaskPriority;
  dueInDays: number | null;
  archived?: boolean;
};

function dayFromToday(offset: number, today: Date): string {
  const day = new Date(today.getFullYear(), today.getMonth(), today.getDate() + offset);
  return localDay(day);
}

const SEED: Record<string, SeedTask[]> = {
  'Website relaunch': [
    { title: 'Write copy for the pricing page', status: 'doing', priority: 'high', dueInDays: 2 },
    { title: 'Collect customer logos', status: 'done', priority: 'low', dueInDays: -6 },
    { title: 'Fix broken links in the footer', status: 'todo', priority: 'normal', dueInDays: -2 },
    { title: 'Review the new homepage design', status: 'todo', priority: 'high', dueInDays: 0 },
    { title: 'Set up redirects from old URLs', status: 'todo', priority: 'normal', dueInDays: 9 },
    { title: 'Compress hero images', status: 'done', priority: 'low', dueInDays: -12, archived: true },
    { title: 'Add the cookie banner', status: 'todo', priority: 'normal', dueInDays: null },
    { title: 'Test the contact form on mobile', status: 'doing', priority: 'normal', dueInDays: 1 },
    { title: 'Publish the launch blog post', status: 'todo', priority: 'high', dueInDays: 14 },
  ],
  'Customer support': [
    { title: 'Reply to the refund backlog', status: 'doing', priority: 'high', dueInDays: -1 },
    { title: 'Update the FAQ for the new plans', status: 'todo', priority: 'normal', dueInDays: 5 },
    { title: 'Train two new support agents', status: 'todo', priority: 'normal', dueInDays: 21 },
    { title: 'Triage login complaints', status: 'done', priority: 'high', dueInDays: -3 },
    { title: 'Write macros for common questions', status: 'todo', priority: 'low', dueInDays: null },
    { title: 'Review last month\'s satisfaction survey', status: 'todo', priority: 'normal', dueInDays: -9 },
    { title: 'Close tickets older than 90 days', status: 'done', priority: 'low', dueInDays: -20, archived: true },
    { title: 'Escalate the billing outage report', status: 'todo', priority: 'high', dueInDays: 0 },
    { title: 'Draft the holiday hours notice', status: 'doing', priority: 'low', dueInDays: 7 },
  ],
  'Q3 planning': [
    { title: 'Collect budget requests from each team', status: 'doing', priority: 'high', dueInDays: 3 },
    { title: 'Book the planning offsite', status: 'done', priority: 'normal', dueInDays: -4 },
    { title: 'Draft the hiring plan', status: 'todo', priority: 'high', dueInDays: 10 },
    { title: 'Summarise Q2 results for the board', status: 'todo', priority: 'normal', dueInDays: -1 },
    { title: 'Agree the three company goals', status: 'todo', priority: 'high', dueInDays: 17 },
    { title: 'Share the roadmap with sales', status: 'todo', priority: 'low', dueInDays: null },
    { title: 'Check last year\'s vendor contracts', status: 'doing', priority: 'normal', dueInDays: -5 },
  ],
};

export function seedDemoData(today = new Date()): void {
  for (const [projectName, tasks] of Object.entries(SEED)) {
    const project = store.createProject(projectName);
    for (const seed of tasks) {
      const dueDate = seed.dueInDays === null ? null : dayFromToday(seed.dueInDays, today);
      let task = buildTask({ projectId: project.id, title: seed.title, priority: seed.priority, dueDate });
      if (seed.status !== 'todo') task = applyTaskPatch(task, { status: seed.status });
      if (seed.archived === true) task = archiveTaskRecord(task);
      store.saveTask(task);
    }
  }
}
