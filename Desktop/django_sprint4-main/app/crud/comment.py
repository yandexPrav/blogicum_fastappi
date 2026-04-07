from sqlalchemy import asc, select
from sqlalchemy.orm import Session

from app.crud.base import get_or_none
from app.db.models import Comment, Post, User
from app.schemas.comment import CommentCreate


def list_comments(db: Session, *, post_id: int | None = None) -> list[Comment]:
    stmt = select(Comment)
    if post_id is not None:
        stmt = stmt.where(Comment.post_id == post_id)
    stmt = stmt.order_by(asc(Comment.created_at))
    return list(db.execute(stmt).scalars().all())


def get_comment(db: Session, comment_id: int) -> Comment | None:
    return get_or_none(db, Comment, comment_id)


def _validate_fk(db: Session, *, author_id: int, post_id: int) -> None:
    author = get_or_none(db, User, author_id)
    if author is None:
        raise ValueError("author_id not found")

    post = get_or_none(db, Post, post_id)
    if post is None:
        raise ValueError("post_id not found")


def create_comment(db: Session, payload: CommentCreate) -> Comment:
    _validate_fk(db, author_id=payload.author_id, post_id=payload.post_id)

    comment = Comment(
        text=payload.text,
        author_id=payload.author_id,
        post_id=payload.post_id,
    )
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment


def update_comment(
    db: Session, comment_id: int, payload: CommentCreate
) -> Comment | None:
    comment = get_comment(db, comment_id)
    if comment is None:
        return None
    _validate_fk(db, author_id=payload.author_id, post_id=payload.post_id)

    comment.text = payload.text
    comment.author_id = payload.author_id
    comment.post_id = payload.post_id
    db.commit()
    db.refresh(comment)
    return comment


def delete_comment(db: Session, comment_id: int) -> bool:
    comment = get_comment(db, comment_id)
    if comment is None:
        return False
    db.delete(comment)
    db.commit()
    return True

