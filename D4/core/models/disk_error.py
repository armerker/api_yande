from pydantic import BaseModel


class ErrorResponse(BaseModel):
    """Базовая модель ошибки"""
    error: str
    description: str
    message: str


class FieldValidationError(ErrorResponse):
    """Ошибка 400: Ошибка валидации поля"""
    error: str = "FieldValidationError"
    description: str = "Error validating field"
    message: str = "Ошибка проверки поля"


class NotFoundError(ErrorResponse):
    """Ошибка 404: Не найдено"""
    error: str = "NotFoundError"
    description: str = "Not Found"
    message: str = "Ресурс не найден."


class ConflictError(ErrorResponse):
    """Ошибка 409: Конфликт (ресурс уже существует)"""
    error: str = "ConflictError"
    description: str = "Conflict"
    message: str = "Ресурс уже существует."


class MethodNotAllowedError(ErrorResponse):
    """Ошибка 405: Метод не разрешен"""
    error: str = "MethodNotAllowedError"
    description: str = "Method Not Allowed"
    message: str = "Метод не поддерживается."


class DiskNotFoundError(ErrorResponse):
    """Ошибка 404: Диск/ресурс не найден"""
    error: str = "DiskNotFoundError"
    description: str = "Resource not found."
    message: str = "Не удалось найти запрошенный ресурс."


class DiskPathPointsToExistingDirectoryError(ErrorResponse):
    """Ошибка 409: Папка уже существует"""
    error: str = "DiskPathPointsToExistingDirectoryError"
    description: str = "Specified path points to existing directory"
    message: str = "Запрашиваемый путь указывает на существующую папку."


class DiskFullError(ErrorResponse):
    """Ошибка 507: Недостаточно места"""
    error: str = "DiskFullError"
    description: str = "Disk Full"
    message: str = "Недостаточно места на диске."


class UnauthorizedError(ErrorResponse):
    """Ошибка 401: Не авторизован"""
    error: str = "UnauthorizedError"
    description: str = "Unauthorized"
    message: str = "Не авторизован."