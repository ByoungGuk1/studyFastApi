from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.repository import todo_repository
from app.schema.todo_schema import TodoCreate


def create_todo(db: Session, todo_data: TodoCreate):
    return todo_repository.create_todo(db, todo_data)


def get_todos(db: Session):
    return todo_repository.get_todos(db)


def get_todo(db: Session, todo_id: int):
    todo = todo_repository.get_todo_by_id(db, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo