from fastapi import APIRouter
from fastapi import HTTPException

from app.schemas.todo import (
    TodoCreate,
    TodoUpdate
)

from app.services.todo_service import (
    TodoService
)

router = APIRouter()

service = TodoService()


@router.post("/todos")
def create_todo(todo: TodoCreate):
    return service.create_todo(todo)


@router.get("/todos")
def get_all_todos():
    return service.get_all_todos()


@router.get("/todos/{todo_id}")
def get_todo(todo_id: str):

    result = service.get_todo(todo_id)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return result


@router.put("/todos/{todo_id}")
def update_todo(
        todo_id: str,
        payload: TodoUpdate
):

    updated = service.update_todo(
        todo_id,
        payload
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return {"message": "updated"}


@router.delete("/todos/{todo_id}")
def delete_todo(todo_id: str):
    service.delete_todo(todo_id)

    return {"message": "deleted"}
