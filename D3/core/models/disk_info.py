from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime


# ============ МОДЕЛИ ДЛЯ УСПЕШНОГО ОТВЕТА ============

class SystemFolders(BaseModel):
    """Системные папки Яндекс.Диска"""
    downloads: str
    applications: str
    screenshots: Optional[str] = None
    photostream: Optional[str] = None
    social: Optional[str] = None
    facebook: Optional[str] = None
    google: Optional[str] = None
    instagram: Optional[str] = None
    vkontakte: Optional[str] = None
    mailru: Optional[str] = None
    odnoklassniki: Optional[str] = None
    scans: Optional[str] = None
    attach: Optional[str] = None
    messenger: Optional[str] = None
    calendar: Optional[str] = None


class UserInfo(BaseModel):
    """Информация о пользователе"""
    uid: str
    login: str
    display_name: str
    country: str
    is_child: bool = False
    reg_time: datetime


class MonthlyTrafficLimitUpgrades(BaseModel):
    """Лимиты трафика"""
    pro: Optional[int] = None


class FileSizeLimitUpgrades(BaseModel):
    """Лимиты размера файлов"""
    paid: Optional[int] = None
    pro: Optional[int] = None


class DiskInfoResponse(BaseModel):
    """Модель успешного ответа API Яндекс.Диска"""
    total_space: int = Field(..., description="Всего места в байтах")
    used_space: int = Field(..., description="Использовано места в байтах")
    trash_size: int = Field(..., description="Размер корзины в байтах")
    max_file_size: int = Field(..., description="Максимальный размер файла")
    paid_max_file_size: Optional[int] = None
    photounlim_size: int = 0
    system_folders: SystemFolders
    is_paid: bool = False
    revision: int
    user: UserInfo
    unlimited_autoupload_enabled: bool = False
    reg_time: datetime
    is_idm_managed_public_access: bool = False
    is_idm_managed_folder_address_access: bool = False
    is_sync_shared_folder_desktop: bool = False
    payment_flow: bool = True
    hide_screenshots_in_photoslice: bool = False
    is_legal_entity: bool = False
    monthly_traffic_limit: int = 2
    monthly_traffic_limit_upgrades: Optional[MonthlyTrafficLimitUpgrades] = None
    file_size_limit_upgrades: Optional[FileSizeLimitUpgrades] = None


# ============ МОДЕЛИ ДЛЯ ОШИБОК ============

class ErrorResponse(BaseModel):
    """Базовая модель ошибки"""
    error: str
    description: str
    message: str


class UnauthorizedError(ErrorResponse):
    """Ошибка 401: Не авторизован"""
    error: str = "UnauthorizedError"
    description: str = "Unauthorized"
    message: str = "Не авторизован."


class NotFoundError(ErrorResponse):
    """Ошибка 404: Не найдено"""
    error: str = "NotFoundError"
    description: str = "Not Found"
    message: str = "Ресурс не найден."


class MethodNotAllowedError(ErrorResponse):
    """Ошибка 405: Метод не разрешен"""
    error: str = "MethodNotAllowedError"
    description: str = "Method Not Allowed"
    message: str = "Метод не разрешен."


class ConflictError(ErrorResponse):
    """Ошибка 409: Конфликт (ресурс уже существует)"""
    error: str = "ConflictError"
    description: str = "Conflict"
    message: str = "Ресурс уже существует."


class DiskFullError(ErrorResponse):
    """Ошибка 507: Недостаточно места"""
    error: str = "DiskFullError"
    description: str = "Disk Full"
    message: str = "Недостаточно места на диске."