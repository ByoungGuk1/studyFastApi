from http.client import HTTPException

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schema.todo_schema import TodoCreate, TodoResponse
from app.service import todo_service

router = APIRouter()


@router.post("/", response_model=TodoResponse)
def create_todo(todo_data: TodoCreate, db: Session = Depends(get_db)):
    return todo_service.create_todo(db, todo_data)


@router.get("/", response_model=list[TodoResponse])
def read_todos(db: Session = Depends(get_db)):
    return todo_service.get_todos(db)


@router.get("/{todo_id}", response_model=TodoResponse)
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    return todo_service.get_todo(db, todo_id)