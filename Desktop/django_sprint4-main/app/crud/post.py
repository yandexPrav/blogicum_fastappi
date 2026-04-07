from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import get_or_none
from app.db.models import Category, Location, Post, User
from app.schemas.post import PostCreate


def list_posts(db: Session) -> list[Post]:
    return list(db.execute(select(Post)).scalars().all())


def get_post(db: Session, post_id: int) -> Post | None:
    return get_or_none(db, Post, post_id)


def _validate_fk(
    db: Session,
    *,
    author_id: int,
    category_id: int | None,
    location_id: int | None,
) -> tuple[User, Category | None, Location | None]:
    author = get_or_none(db, User, author_id)
    if author is None:
        raise ValueError("author_id not found")

    category = None
    if category_id is not None:
        category = get_or_none(db, Category, category_id)
        if category is None:
            raise ValueError("category_id not found")

    location = None
    if location_id is not None:
        location = get_or_none(db, Location, location_id)
        if location is None:
            raise ValueError("location_id not found")

    return author, category, location


def create_post(db: Session, payload: PostCreate) -> Post:
    _validate_fk(
        db,
        author_id=payload.author_id,
        category_id=payload.category_id,
        location_id=payload.location_id,
    )

    post = Post(
        title=payload.title,
        text=payload.text,
        pub_date=payload.pub_date,
        image=payload.image,
        author_id=payload.author_id,
        category_id=payload.category_id,
        location_id=payload.location_id,
        is_published=payload.is_published,
    )
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


def update_post(db: Session, post_id: int, payload: PostCreate) -> Post | None:
    post = get_post(db, post_id)
    if post is None:
        return None

    _validate_fk(
        db,
        author_id=payload.author_id,
        category_id=payload.category_id,
        location_id=payload.location_id,
    )

    post.title = payload.title
    post.text = payload.text
    post.pub_date = payload.pub_date
    post.image = payload.image
    post.author_id = payload.author_id
    post.category_id = payload.category_id
    post.location_id = payload.location_id
    post.is_published = payload.is_published

    db.commit()
    db.refresh(post)
    return post


def delete_post(db: Session, post_id: int) -> bool:
    post = get_post(db, post_id)
    if post is None:
        return False
    db.delete(post)
    db.commit()
    return True

