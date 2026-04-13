from sqlalchemy.orm import Session

from app.common.exceptions import not_found
from app.todo.repository import TodoRepository
from app.todo.schemas import TodoCreateRequest, TodoUpdateRequest


class TodoService:
    def __init__(self, repository: TodoRepository | None = None) -> None:
        self.repository = repository or TodoRepository()

    def get_todos(self, db: Session):
        return self.repository.find_all(db)

    def get_todo(self, db: Session, todo_id: int):
        todo = self.repository.find_by_id(db, todo_id)
        if todo is None:
            raise not_found("Todo not found")
        return todo

    def create_todo(self, db: Session, request: TodoCreateRequest):
        return self.repository.save(db, request)

    def update_todo(self, db: Session, todo_id: int, request: TodoUpdateRequest):
        todo = self.repository.find_by_id(db, todo_id)
        if todo is None:
            raise not_found("Todo not found")
        return self.repository.update(db, todo, request)

    def delete_todo(self, db: Session, todo_id: int) -> None:
        todo = self.repository.find_by_id(db, todo_id)
        if todo is None:
            raise not_found("Todo not found")
        self.repository.delete(db, todo)
