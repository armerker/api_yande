from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from core.models.disk_common import Embedded, CommentIds, Size


class TrashItem(BaseModel):
    """Модель элемента в корзине"""
    path: str
    type: str
    name: str
    created: datetime
    modified: datetime
    resource_id: str
    revision: int
    comment_ids: CommentIds
    exif: dict = {}
    origin_path: Optional[str] = None
    deleted: Optional[datetime] = None
    size: Optional[int] = None
    mime_type: Optional[str] = None
    md5: Optional[str] = None
    sha256: Optional[str] = None
    preview: Optional[str] = None
    sizes: Optional[List[Size]] = None


class TrashResponse(BaseModel):
    """Модель ответа при просмотре корзины"""
    path: str
    type: str
    name: str
    created: datetime
    modified: datetime
    embedded: Embedded = Field(alias="_embedded")

    class Config:
        populate_by_name = True