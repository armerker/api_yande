import allure
import requests
from core.models import DiskInfoResponse


def test_get_disk_info_success(api):
    """TC-01: Получение информации о диске с токеном"""

    response = api.get_post()

    assert response.status_code == 200

    data = DiskInfoResponse(**response.json())

    assert data.user.login == "armerker1"
    assert data.user.display_name == "armerker1"
    assert data.total_space > 0
    assert data.used_space >= 0


def test_get_disk_info_unauthorized(api):
    """TC-02: Получение информации о диске без токена"""

    # Создаем клиент без токена
    api_no_auth = YandexAPI()
    api_no_auth.auth = None

    response = api_no_auth.get_post()

    assert response.status_code == 401

    error = UnauthorizedError(**response.json())

    assert error.error == "UnauthorizedError"
    assert error.description == "Unauthorized"
    assert error.message == "Не авторизован."