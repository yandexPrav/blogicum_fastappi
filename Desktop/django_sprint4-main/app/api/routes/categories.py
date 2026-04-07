from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.crud.category import (
    create_category,
    delete_category,
    get_category,
    list_categories,
    update_category,
)
from app.db.session import get_db
from app.schemas.category import CategoryCreate, CategoryRead


router = APIRouter()


@router.get("", response_model=list[CategoryRead])
def list_all_categories(db: Session = Depends(get_db)) -> list[CategoryRead]:
    return list_categories(db)


@router.post("", response_model=CategoryRead, status_code=status.HTTP_201_CREATED)
def create_new_category(payload: CategoryCreate, db: Session = Depends(get_db)) -> CategoryRead:
    return create_category(db, payload)


@router.get("/{category_id}", response_model=CategoryRead)
def get_category_by_id(category_id: int, db: Session = Depends(get_db)) -> CategoryRead:
    category = get_category(db, category_id)
    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Category not found"
        )
    return category


@router.put("/{category_id}", response_model=CategoryRead)
def update_category_by_id(
    category_id: int, payload: CategoryCreate, db: Session = Depends(get_db)
) -> CategoryRead:
    category = update_category(db, category_id, payload)
    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Category not found"
        )
    return category


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category_by_id(
    category_id: int, db: Session = Depends(get_db)
) -> Response:
    deleted = delete_category(db, category_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Category not found"
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)

