from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.crud.post import create_post, delete_post, get_post, list_posts, update_post
from app.db.session import get_db
from app.schemas.post import PostCreate, PostRead


router = APIRouter()


@router.get("", response_model=list[PostRead])
def list_all_posts(db: Session = Depends(get_db)) -> list[PostRead]:
    return list_posts(db)


@router.post("", response_model=PostRead, status_code=status.HTTP_201_CREATED)
def create_new_post(payload: PostCreate, db: Session = Depends(get_db)) -> PostRead:
    try:
        return create_post(db, payload)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/{post_id}", response_model=PostRead)
def get_post_by_id(post_id: int, db: Session = Depends(get_db)) -> PostRead:
    post = get_post(db, post_id)
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return post


@router.put("/{post_id}", response_model=PostRead)
def update_post_by_id(post_id: int, payload: PostCreate, db: Session = Depends(get_db)) -> PostRead:
    try:
        post = update_post(db, post_id, payload)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return post


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post_by_id(post_id: int, db: Session = Depends(get_db)) -> Response:
    deleted = delete_post(db, post_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

