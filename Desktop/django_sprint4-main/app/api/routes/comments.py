from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from app.crud.comment import create_comment, delete_comment, get_comment, list_comments, update_comment
from app.db.session import get_db
from app.schemas.comment import CommentCreate, CommentRead


router = APIRouter()


@router.get("", response_model=list[CommentRead])
def list_all_comments(
    post_id: int | None = Query(default=None),
    db: Session = Depends(get_db),
) -> list[CommentRead]:
    return list_comments(db, post_id=post_id)


@router.post("", response_model=CommentRead, status_code=status.HTTP_201_CREATED)
def create_new_comment(payload: CommentCreate, db: Session = Depends(get_db)) -> CommentRead:
    try:
        return create_comment(db, payload)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/{comment_id}", response_model=CommentRead)
def get_comment_by_id(comment_id: int, db: Session = Depends(get_db)) -> CommentRead:
    comment = get_comment(db, comment_id)
    if comment is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")
    return comment


@router.put("/{comment_id}", response_model=CommentRead)
def update_comment_by_id(
    comment_id: int, payload: CommentCreate, db: Session = Depends(get_db)
) -> CommentRead:
    try:
        comment = update_comment(db, comment_id, payload)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    if comment is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")
    return comment


@router.delete("/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_comment_by_id(comment_id: int, db: Session = Depends(get_db)) -> Response:
    deleted = delete_comment(db, comment_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

