from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=256)
    text: str
    pub_date: datetime
    image: Optional[str] = None
    author_id: int
    category_id: Optional[int] = None
    location_id: Optional[int] = None
    is_published: Optional[bool] = True


class PostCreate(PostBase):
    pass


class PostUpdate(PostBase):
    pass


class PostRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    text: str
    pub_date: datetime
    image: Optional[str]
    author_id: int
    category_id: Optional[int]
    location_id: Optional[int]
    is_published: bool
    created_at: datetime

