from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import get_settings
from app.core.database import Base, engine
from app.todo.router import router as todo_router
from app.todo import models as todo_models  # noqa: F401
from app.user.router import router as user_router
from app.user import models as user_models  # noqa: F401


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


settings = get_settings()
app = FastAPI(title=settings.app_name, lifespan=lifespan)


@app.get("/")
def root():
    return {"message": f"{settings.app_name} is running", "env": settings.app_env}


app.include_router(todo_router, prefix="/api/todos", tags=["todos"])
app.include_router(user_router, prefix="/api/users", tags=["users"])
