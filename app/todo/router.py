from fastapi import APIRouter, status

from app.common.dependencies import DbSession
from app.common.responses import success_response
from app.todo.schemas import TodoCreateRequest, TodoResponse, TodoUpdateRequest
from app.todo.service import TodoService

router = APIRouter()
service = TodoService()


@router.get("", response_model=dict)
def read_todos(db: DbSession):
    todos = service.get_todos(db)
    data = [TodoResponse.model_validate(todo).model_dump() for todo in todos]
    return success_response(data=data)


@router.get("/{todo_id}", response_model=dict)
def read_todo(todo_id: int, db: DbSession):
    todo = service.get_todo(db, todo_id)
    return success_response(data=TodoResponse.model_validate(todo).model_dump())


@router.post("", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_todo(request: TodoCreateRequest, db: DbSession):
    todo = service.create_todo(db, request)
    return success_response(data=TodoResponse.model_validate(todo).model_dump(), message="Todo created")


@router.put("/{todo_id}", response_model=dict)
def update_todo(todo_id: int, request: TodoUpdateRequest, db: DbSession):
    todo = service.update_todo(db, todo_id, request)
    return success_response(data=TodoResponse.model_validate(todo).model_dump(), message="Todo updated")


@router.delete("/{todo_id}", response_model=dict)
def delete_todo(todo_id: int, db: DbSession):
    service.delete_todo(db, todo_id)
    return success_response(data=None, message="Todo deleted")
