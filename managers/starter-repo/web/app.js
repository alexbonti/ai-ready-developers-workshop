// The board: pick a project, see its tasks. Reads the JSON API only.
const projectSelect = document.querySelector('#project');
const taskRows = document.querySelector('#tasks');
const message = document.querySelector('#message');

async function getJson(path) {
  const response = await fetch(path);
  if (!response.ok) throw new Error(`${path}: ${response.status}`);
  return response.json();
}

function cell(text, className) {
  const td = document.createElement('td');
  if (className) {
    const span = document.createElement('span');
    span.className = className;
    span.textContent = text;
    td.append(span);
  } else {
    td.textContent = text;
  }
  return td;
}

function showMessage(text) {
  message.textContent = text;
  message.hidden = text === '';
}

async function showTasks(projectId) {
  const tasks = await getJson(`/tasks?projectId=${encodeURIComponent(projectId)}`);
  // Archived tasks have left the board.
  const open = tasks.filter((task) => task.archivedAt === null);
  taskRows.replaceChildren(
    ...open.map((task) => {
      const row = document.createElement('tr');
      row.append(
        cell(task.title),
        cell(task.status, `status status-${task.status}`),
        cell(task.priority),
        cell(task.dueDate ?? '—'),
      );
      return row;
    }),
  );
  showMessage(open.length === 0 ? 'No tasks in this project.' : '');
}

async function start() {
  try {
    const projects = await getJson('/projects');
    projectSelect.replaceChildren(
      ...projects.map((project) => new Option(project.name, project.id)),
    );
    if (projects.length === 0) {
      showMessage('No projects yet.');
      return;
    }
    projectSelect.addEventListener('change', () => showTasks(projectSelect.value));
    await showTasks(projectSelect.value);
  } catch (error) {
    showMessage(`Could not load the board: ${error.message}`);
  }
}

start();
