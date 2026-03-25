import sys
import os
import allure

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.api_client import YandexAPI
from core.request_wrapper import RequestWrapper
from core.models import DiskInfoResponse, UnauthorizedError


@allure.title("TC-01: Получение информации о диске с токеном")
def test_get_disk_info_success(api):
    """Проверка GET запроса к /v1/disk/ с валидным токеном"""

    response = api.get_disk_info()

    assert response.status_code == 200

    data = DiskInfoResponse(**response.json())

    assert data.user.login == "armerker1"
    assert data.user.display_name == "armerker1"
    assert data.total_space > 0
    assert data.used_space >= 0


@allure.title("TC-02: Получение информации о диске без токена")
def test_get_disk_info_unauthorized():
    """Проверка GET запроса к /v1/disk/ без токена (должен вернуть 401)"""

    # Создаем клиент без токена
    api_no_auth = YandexAPI()
    api_no_auth.auth = None
    api_no_auth.client = RequestWrapper(api_no_auth.url, None)

    response = api_no_auth.get_disk_info()

    assert response.status_code == 401

    error = UnauthorizedError(**response.json())

    assert error.error == "UnauthorizedError"
    assert error.description == "Unauthorized"
    assert error.message == "Не авторизован."