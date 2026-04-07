from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class CommentBase(BaseModel):
    text: str
    author_id: int
    post_id: int


class CommentCreate(CommentBase):
    pass


class CommentUpdate(CommentBase):
    # На PUT позволяем обновлять текст, автор и пост тоже (если нужно).
    text: str
    author_id: int
    post_id: int


class CommentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    text: str
    author_id: int
    post_id: int
    created_at: datetime

