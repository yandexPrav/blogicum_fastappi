from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class CategoryBase(BaseModel):
    title: str = Field(min_length=1, max_length=256)
    description: str
    slug: str = Field(min_length=1, max_length=255)
    is_published: Optional[bool] = True


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(CategoryBase):
    pass


class CategoryRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    slug: str
    is_published: bool
    created_at: datetime

