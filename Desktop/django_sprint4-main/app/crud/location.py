from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import get_or_none
from app.db.models import Location
from app.schemas.location import LocationCreate, LocationRead


def list_locations(db: Session) -> list[Location]:
    return list(db.execute(select(Location)).scalars().all())


def get_location(db: Session, location_id: int) -> Location | None:
    return get_or_none(db, Location, location_id)


def create_location(db: Session, payload: LocationCreate) -> Location:
    location = Location(name=payload.name, is_published=payload.is_published)
    db.add(location)
    db.commit()
    db.refresh(location)
    return location


def update_location(db: Session, location_id: int, payload: LocationCreate) -> Location | None:
    location = get_location(db, location_id)
    if location is None:
        return None
    location.name = payload.name
    location.is_published = payload.is_published
    db.commit()
    db.refresh(location)
    return location


def delete_location(db: Session, location_id: int) -> bool:
    location = get_location(db, location_id)
    if location is None:
        return False
    db.delete(location)
    db.commit()
    return True

