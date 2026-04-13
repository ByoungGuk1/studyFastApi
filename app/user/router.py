from fastapi import APIRouter, status

from app.common.dependencies import DbSession
from app.common.responses import success_response
from app.user.schemas import UserCreateRequest, UserResponse
from app.user.service import UserService

router = APIRouter()
service = UserService()


@router.get("", response_model=dict)
def read_users(db: DbSession):
    users = service.get_users(db)
    data = [UserResponse.model_validate(user).model_dump() for user in users]
    return success_response(data=data)


@router.post("", response_model=dict, status_code=status.HTTP_201_CREATED)
def create_user(request: UserCreateRequest, db: DbSession):
    user = service.create_user(db, request)
    return success_response(data=UserResponse.model_validate(user).model_dump(), message="User created")
