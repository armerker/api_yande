from pydantic import BaseModel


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