import sys
import os
import allure

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.api_client import YandexAPI
from core.request_wrapper import RequestWrapper
from core.models import (
    DiskResourceResponse,
    FieldValidationError,
    ConflictError,
    DiskPathPointsToExistingDirectoryError,
    DiskNotFoundError,
    TrashResponse,
)


@allure.title('TC-01: Создание новой папки')
def test_tc01_create_folder(api, folder_factory) :
    """Позитивный тест создания папки"""

    folder_path = folder_factory("test_folder")
    response = api.get_folder(folder_path)

    assert response.status_code == 200

    data = DiskResourceResponse(**response.json())
    assert data.type == "dir"
    assert data.name == "test_folder"
    assert data.resource_id is not None


@allure.title('TC-02: Создание папки без обязательного параметра path')
def test_tc02_create_folder_non_path(api):
    """Негативный тест: Создание папки без параметра пути"""

    response = api.post_folder("")
    assert response.status_code == 400

    error = FieldValidationError(**response.json())

    assert error.error == "FieldValidationError"

@allure.title("Создание папки, которая уже существует")
def test_tc03_create_post_folder(api, folder_factory) :
    """Негативный тест: создание папки, которая уже существует"""
    folder_path = folder_factory()
    response = api.post_folder(folder_path)
    assert response.status_code == 409

    error = DiskPathPointsToExistingDirectoryError(**response.json())
    assert "существует" in error.message

@allure.title("TC-04: Создание папки с длинным именем (255 символов)")
def test_tc04_create_longname_folder(api):
    """Тест создания папки с длинным именем (255 символов)"""

    name_255 = "a" * 255
    folder_path = f"/{name_255}"
    response = api.post_folder(folder_path)
    assert response.status_code == 201, f"255 символов: ожидался 201, получен {response.status_code}"


    response = api.get_folder(folder_path)
    assert response.status_code == 200


    api.delete_folder(folder_path)

@allure.title('TC-05: Удаление существующей папки')
def test_tc05_delete_folder(api, folder_factory) :
    """Позитивный тест удаления папки"""

    folder_path = folder_factory()
    response = api.delete_folder(folder_path)
    assert response.status_code == 204

    response = api.get_folder(folder_path)
    assert response.status_code == 404


@allure.title("TC-06: Удаление несуществующей папки")
def test_tc06_delete_nonexistent_folder(api):
    """Негативный тест: удаление несуществующей папки"""

    response = api.delete_folder('nonexistent_folder_12345')
    assert response.status_code == 404

    error = DiskNotFoundError(**response.json())
    assert error.error == "DiskNotFoundError"







import uuid
@allure.title("TC-07: Восстановление папки из корзины")
def test_tc07_restore_folder(api):
    folder_name = f"test_restore_{uuid.uuid4().hex[:8]}"
    folder_path = f"/{folder_name}"

    response = api.post_folder(folder_path)
    assert response.status_code == 201

    response = api.get_folder(folder_path)
    data = response.json()
    resource_id = data.get("resource_id")

    response = api.delete_folder(folder_path, permanently=False)
    assert response.status_code == 204

    response = api.get_trash()
    trash = TrashResponse(**response.json())

    for item in trash.embedded.items:
        if item.name == folder_name:
            restore_path = item.path.replace("trash:", "")
            restore_response = api.restore_folder(restore_path)
            assert restore_response.status_code == 201
            break

    response = api.get_folder(folder_path)
    assert response.status_code == 200

    restored = DiskResourceResponse(**response.json())
    assert restored.name == folder_name
    assert restored.type == "dir"
    assert restored.resource_id == resource_id

    api.delete_folder(folder_path, permanently=True)





@allure.title("TC-08: Восстановление несуществующей папки из корзины")
def test_tc08_restore_nonexistent_folder(api):
    folder_path = "/nonexistent_folder_12345"

    response = api.restore_folder(folder_path)
    assert response.status_code == 404

    error = DiskNotFoundError(**response.json())
    assert error.error == "DiskNotFoundError"

