from pydantic import BaseModel
from typing import Optional, List


class CommentIds(BaseModel):
    """Идентификаторы комментариев"""
    public_resource: str
    private_resource: str


class Size(BaseModel):
    """Размеры изображений"""
    url: str
    name: str


class EmbeddedItems(BaseModel):
    """Вложенные элементы (для папок)"""
    path: str
    type: str
    name: str
    created: str
    modified: str
    size: Optional[int] = None
    mime_type: Optional[str] = None
    md5: Optional[str] = None
    sha256: Optional[str] = None
    resource_id: str
    revision: int
    comment_ids: Optional[CommentIds] = None
    file: Optional[str] = None
    preview: Optional[str] = None
    origin_path: Optional[str] = None
    deleted: Optional[str] = None


class Embedded(BaseModel):
    """Структура _embedded"""
    path: str
    limit: int
    offset: int
    sort: str
    total: int
    items: List[EmbeddedItems] = []