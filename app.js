const taskInput = document.getElementById('taskInput');
const addBtn = document.getElementById('addBtn');
const taskList = document.getElementById('taskList');

const API = 'http://127.0.0.1:5000';

// جيب كل التasks من السيرفر
async function loadTasks() {
  const res = await fetch(`${API}/tasks`);
  const tasks = await res.json();
  taskList.innerHTML = '';
  tasks.forEach(task => renderTask(task));
}

// ارسم الـ task على الشاشة
function renderTask(task) {
  const li = document.createElement('li');
  if (task.done) li.classList.add('done');

  li.innerHTML = `
    <span>${task.text}</span>
    <button class="delete-btn">Delete</button>
  `;

  // Toggle done
  li.querySelector('span').addEventListener('click', async () => {
    await fetch(`${API}/tasks/${task.id}`, { method: 'PUT' });
    loadTasks();
  });

  // Delete
  li.querySelector('.delete-btn').addEventListener('click', async () => {
    await fetch(`${API}/tasks/${task.id}`, { method: 'DELETE' });
    loadTasks();
  });

  taskList.appendChild(li);
}

// ضيف task جديدة
addBtn.addEventListener('click', addTask);
taskInput.addEventListener('keypress', (e) => {
  if (e.key === 'Enter') addTask();
});

async function addTask() {
  const text = taskInput.value.trim();
  if (!text) return;

  await fetch(`${API}/tasks`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text })
  });

  taskInput.value = '';
  loadTasks();
}

// ابدأ
loadTasks();