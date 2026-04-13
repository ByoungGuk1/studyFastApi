from sqlalchemy import select
from sqlalchemy.orm import Session

from app.user.models import User
from app.user.schemas import UserCreateRequest


class UserRepository:
    def find_all(self, db: Session) -> list[User]:
        return list(db.scalars(select(User).order_by(User.id.desc())).all())

    def find_by_email(self, db: Session, email: str) -> User | None:
        return db.scalar(select(User).where(User.email == email))

    def save(self, db: Session, request: UserCreateRequest) -> User:
        user = User(email=request.email, name=request.name)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
