from sqlalchemy.orm import Session

from app.common.exceptions import bad_request
from app.user.repository import UserRepository
from app.user.schemas import UserCreateRequest


class UserService:
    def __init__(self, repository: UserRepository | None = None) -> None:
        self.repository = repository or UserRepository()

    def get_users(self, db: Session):
        return self.repository.find_all(db)

    def create_user(self, db: Session, request: UserCreateRequest):
        existing = self.repository.find_by_email(db, request.email)
        if existing is not None:
            raise bad_request("Email already exists")
        return self.repository.save(db, request)
