import json

from app.repositories.todo_repository import TodoRepository
from app.database.redis_client import redis_client
from app.core.config import settings

repo = TodoRepository()


class TodoService:

    def create_todo(self, data):

        todo_id = repo.create_todo(
            data.title,
            data.description
        )

        return {"id": todo_id}

    def get_todo(self, todo_id):

        cache_key = f"todo:{todo_id}"

        cached = redis_client.get(cache_key)

        if cached:
            print("CACHE HIT")
            return json.loads(cached)

        print("CACHE MISS")

        todo = repo.get_todo(todo_id)

        if not todo:
            return None

        result = {
            "id": str(todo.id),
            "title": todo.title,
            "description": todo.description,
            "completed": todo.completed
        }

        redis_client.setex(
            cache_key,
            settings.CACHE_TTL,
            json.dumps(result)
        )

        print("CACHE SAVED:", cache_key)

        saved = redis_client.get(cache_key)

        print("REDIS VALUE:", saved)

        return result

    def get_all_todos(self):

        todos = repo.get_all_todos()

        result = []

        for todo in todos:
            result.append({
                "id": str(todo.id),
                "title": todo.title,
                "description": todo.description,
                "completed": todo.completed
            })

        return result

    def update_todo(self, todo_id, payload):

        existing = repo.get_todo(todo_id)

        if not existing:
            return None

        title = (
            payload.title
            if payload.title is not None
            else existing.title
        )

        description = (
            payload.description
            if payload.description is not None
            else existing.description
        )

        completed = (
            payload.completed
            if payload.completed is not None
            else existing.completed
        )

