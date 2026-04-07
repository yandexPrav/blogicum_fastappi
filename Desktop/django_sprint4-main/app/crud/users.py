from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import get_or_none
from app.db.models import User
from app.schemas.users import UserCreate, UserRead


def list_users(db: Session) -> list[User]:
    return list(db.execute(select(User)).scalars().all())


def get_user(db: Session, user_id: int) -> User | None:
    return get_or_none(db, User, user_id)


def create_user(db: Session, payload: UserCreate) -> User:
    user = User(username=payload.username)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_user(db: Session, user_id: int, payload: UserCreate) -> User | None:
    user = get_user(db, user_id)
    if user is None:
        return None
    user.username = payload.username
    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int) -> bool:
    user = get_user(db, user_id)
    if user is None:
        return False
    db.delete(user)
    db.commit()
    return True

