const API_URL = "";

async function loadTodos() {
    try {
        const response = await fetch("/todos");

        const todos = await response.json();

        const container =
            document.getElementById("todo-list");

        container.innerHTML = "";

        todos.forEach(todo => {

            const completed =
                todo.completed ? "✅" : "⬜";

            container.innerHTML += `
                <div class="todo-card">

                    <h3>
                        ${completed}
                        ${todo.title}
                    </h3>

                    <p>${todo.description}</p>

                    <button
                        class="delete-btn"
                        onclick="deleteTodo('${todo.id}')">
                        Delete
                    </button>

                </div>
            `;
        });

    } catch (error) {
        console.error(
            "Failed to load todos:",
            error
        );
    }
}

async function createTodo() {

    const title =
        document.getElementById("title").value;

    const description =
        document.getElementById("description").value;

    if (!title.trim()) {

        alert("Title is required");

        return;
    }

    try {

        const response = await fetch(
            "/todos",
            {
                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify({
                    title,
                    description
                })
            }
        );

        if (!response.ok) {

            throw new Error(
                "Failed to create todo"
            );
        }

        document.getElementById(
            "title"
        ).value = "";

        document.getElementById(
            "description"
        ).value = "";

        loadTodos();

    } catch (error) {

        console.error(error);

        alert(
            "Failed to create todo"
        );
    }
}

async function deleteTodo(id) {

    try {

        const response =
            await fetch(
                `/todos/${id}`,
                {
                    method: "DELETE"
                }
            );

        if (!response.ok) {

            throw new Error(
                "Failed to delete"
            );
        }

        loadTodos();

    } catch (error) {

        console.error(error);

        alert(
            "Failed to delete todo"
        );
    }
}

window.onload = function () {
    loadTodos();
};
