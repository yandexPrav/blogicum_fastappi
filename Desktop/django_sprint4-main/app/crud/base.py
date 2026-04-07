from typing import Any

from sqlalchemy import delete, select
from sqlalchemy.orm import Session


def get_or_none(db: Session, model: Any, obj_id: int):
    stmt = select(model).where(model.id == obj_id)
    return db.execute(stmt).scalar_one_or_none()


def delete_obj(db: Session, obj: Any) -> None:
    db.execute(delete(obj))

