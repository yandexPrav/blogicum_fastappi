from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.crud.location import create_location, delete_location, get_location, list_locations, update_location
from app.db.session import get_db
from app.schemas.location import LocationCreate, LocationRead


router = APIRouter()


@router.get("", response_model=list[LocationRead])
def list_all_locations(db: Session = Depends(get_db)) -> list[LocationRead]:
    return list_locations(db)


@router.post("", response_model=LocationRead, status_code=status.HTTP_201_CREATED)
def create_new_location(payload: LocationCreate, db: Session = Depends(get_db)) -> LocationRead:
    return create_location(db, payload)


@router.get("/{location_id}", response_model=LocationRead)
def get_location_by_id(location_id: int, db: Session = Depends(get_db)) -> LocationRead:
    location = get_location(db, location_id)
    if location is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Location not found")
    return location


@router.put("/{location_id}", response_model=LocationRead)
def update_location_by_id(
    location_id: int, payload: LocationCreate, db: Session = Depends(get_db)
) -> LocationRead:
    location = update_location(db, location_id, payload)
    if location is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Location not found")
    return location


@router.delete("/{location_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_location_by_id(location_id: int, db: Session = Depends(get_db)) -> Response:
    deleted = delete_location(db, location_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Location not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

