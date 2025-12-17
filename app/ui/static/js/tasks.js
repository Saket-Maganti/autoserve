fetch("/tasks")
  .then(res => res.json())
  .then(tasks => {
    const container = document.getElementById("tasks");

    tasks.forEach(task => {
      const div = document.createElement("div");
      div.className = "card";

      div.innerHTML = `
        <h3>${task.name}</h3>
        <p>Status: <span class="badge ${task.status}">${task.status}</span></p>
        <button class="danger" onclick="deleteTask(${task.id})">Delete</button>
      `;

      container.appendChild(div);
    });
  });

function deleteTask(id) {
  fetch(`/tasks/${id}`, { method: "DELETE" })
    .then(() => location.reload());
}
