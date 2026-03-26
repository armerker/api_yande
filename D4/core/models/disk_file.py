from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class UploadUrlResponse(BaseModel):
    """Модель ответа при получении URL для загрузки"""
    href: str
    method: str = "PUT"


class DownloadUrlResponse(BaseModel):
    """Модель ответа при получении URL для скачивания"""
    href: str


class FileInfoResponse(BaseModel):
    """Модель ответа при получении информации о файле"""
    path: str
    type: str
    name: str
    created: datetime
    modified: datetime
    size: int
    mime_type: str
    md5: str
    sha256: str
    media_type: str
    resource_id: str
    revision: int
    file: Optional[str] = None


class CopyResponse(BaseModel):
    """Модель ответа при копировании (ссылка на ресурс)"""
    method: str
    href: str
    templated: bool = False


class CopyConflictError(BaseModel):
    """Модель ошибки при копировании существующего файла"""
    error: str = "DiskResourceAlreadyExistsError"
    description: str = "Resource already exists"
    message: str = "Ресурс уже существует."