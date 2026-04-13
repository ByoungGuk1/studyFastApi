from sqlalchemy import select
from sqlalchemy.orm import Session

from app.todo.models import Todo
from app.todo.schemas import TodoCreateRequest, TodoUpdateRequest


class TodoRepository:
    def find_all(self, db: Session) -> list[Todo]:
        return list(db.scalars(select(Todo).order_by(Todo.id.desc())).all())

    def find_by_id(self, db: Session, todo_id: int) -> Todo | None:
        return db.get(Todo, todo_id)

    def save(self, db: Session, request: TodoCreateRequest) -> Todo:
        todo = Todo(title=request.title, description=request.description)
        db.add(todo)
        db.commit()
        db.refresh(todo)
        return todo

    def update(self, db: Session, todo: Todo, request: TodoUpdateRequest) -> Todo:
        if request.title is not None:
            todo.title = request.title
        if request.description is not None:
            todo.description = request.description
        if request.done is not None:
            todo.done = request.done
        db.commit()
        db.refresh(todo)
        return todo

    def delete(self, db: Session, todo: Todo) -> None:
        db.delete(todo)
        db.commit()
