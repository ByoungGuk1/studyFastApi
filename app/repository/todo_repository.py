from sqlalchemy.orm import Session
from app.model.todo_model import Todo
from app.schema.todo_schema import TodoCreate


def create_todo(db: Session, todo_data: TodoCreate):
    todo = Todo(title=todo_data.title)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


def get_todos(db: Session):
    return db.query(Todo).all()


def get_todo_by_id(db: Session, todo_id: int):
    return db.query(Todo).filter(Todo.id == todo_id).first()