from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from core.models.disk_common import CommentIds, Embedded, Size


class DiskResourceResponse(BaseModel):
    """Модель ответа при получении информации о ресурсе (папка/файл)"""
    path: str
    type: str  # "dir" или "file"
    name: str
    created: datetime
    modified: datetime
    size: Optional[int] = 0
    mime_type: Optional[str] = None
    md5: Optional[str] = None
    sha256: Optional[str] = None
    resource_id: str
    revision: int
    comment_ids: Optional[CommentIds] = None
    _embedded: Optional[Embedded] = None
    exif: Optional[dict] = None
    preview: Optional[str] = None
    sizes: Optional[List[Size]] = None