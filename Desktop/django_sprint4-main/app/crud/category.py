from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import get_or_none
from app.db.models import Category
from app.schemas.category import CategoryCreate, CategoryRead


def list_categories(db: Session) -> list[Category]:
    return list(db.execute(select(Category)).scalars().all())


def get_category(db: Session, category_id: int) -> Category | None:
    return get_or_none(db, Category, category_id)


def create_category(db: Session, payload: CategoryCreate) -> Category:
    category = Category(
        title=payload.title,
        description=payload.description,
        slug=payload.slug,
        is_published=payload.is_published,
    )
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


def update_category(
    db: Session, category_id: int, payload: CategoryCreate
) -> Category | None:
    category = get_category(db, category_id)
    if category is None:
        return None
    category.title = payload.title
    category.description = payload.description
    category.slug = payload.slug
    category.is_published = payload.is_published
    db.commit()
    db.refresh(category)
    return category


def delete_category(db: Session, category_id: int) -> bool:
    category = get_category(db, category_id)
    if category is None:
        return False
    db.delete(category)
    db.commit()
    return True

