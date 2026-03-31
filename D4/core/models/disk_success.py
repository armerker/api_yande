from pydantic import BaseModel


class SuccessResponse(BaseModel):
    """Модель для успешных операций без тела ответа"""
    status_code: int
    message: str = "Success"