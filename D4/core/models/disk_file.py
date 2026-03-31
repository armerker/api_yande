from pydantic import BaseModel, Field
from typing import Optional, List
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


FILE_LIST_SCHEMA = {
    "type": "object",
    "required": ["path", "type", "name", "created", "modified", "_embedded"],
    "properties": {
        "path": {"type": "string"},
        "type": {"type": "string", "enum": ["dir"]},
        "name": {"type": "string"},
        "created": {"type": "string"},
        "modified": {"type": "string"},
        "_embedded": {
            "type": "object",
            "required": ["items"],
            "properties": {
                "items": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["name", "type", "size", "mime_type", "created", "modified", "path"],
                        "properties": {
                            "name": {"type": "string"},
                            "type": {"type": "string", "enum": ["file"]},
                            "size": {"type": "integer", "minimum": 0},
                            "mime_type": {"type": "string"},
                            "created": {"type": "string"},
                            "modified": {"type": "string"},
                            "path": {"type": "string"},
                            "resource_id": {"type": "string"},
                            "revision": {"type": "integer"}
                        }
                    }
                }
            }
        }
    }
}

class FileItem(BaseModel):
    """Модель элемента файла в списке"""
    name: str
    type: str = "file"
    size: int
    mime_type: str
    created: datetime
    modified: datetime
    path: str
    resource_id: str
    revision: int


class FileListResponse(BaseModel):
    """Модель ответа при получении списка файлов в папке"""
    path: str
    type: str = "dir"
    name: str
    created: datetime
    modified: datetime
    embedded: dict = Field(alias="_embedded")

    class Config:
        populate_by_name = True

    @property
    def items(self) -> List[FileItem]:
        if "items" in self.embedded:
            return [FileItem(**item) for item in self.embedded["items"]]
        return []
