import allure
import uuid
import sys
import os
import jsonschema

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.api_client import YandexAPI
from core.models import (
    UploadUrlResponse,
    FileListResponse,
    FILE_LIST_SCHEMA,
)


@allure.title("TC-07: Получение списка файлов в папке")
def test_tc07_get_file_list(api, folder_factory):
    """Тест получения списка файлов в папке"""

    folder = folder_factory("test_files")
    file_content = "test content"
    file_names = []

    # Создаем 3 файла
    for i in range(3):
        file_name = f"file_{uuid.uuid4().hex[:8]}.txt"
        file_names.append(file_name)
        file_path = f"{folder}/{file_name}"

        upload_response = api.get_upload_url(file_path, overwrite=True)
        assert upload_response.status_code == 200
        upload_data = UploadUrlResponse(**upload_response.json())

        upload_file_response = api.upload_file(upload_data.href, file_content)
        assert upload_file_response.status_code in [200, 201]

    response = api.get_resource_info(folder)
    assert response.status_code == 200

    # Проверяем JSON Schema
    jsonschema.validate(instance=response.json(), schema=FILE_LIST_SCHEMA)


    file_list = FileListResponse(**response.json())
    assert file_list.type == "dir"
    assert file_list.name == "test_files"

    # Проверяем количество файлов
    items = file_list.items
    assert len(items) == 3

    # Собираем имена из ответа
    found_names = set()
    for item in items:
        assert item.type == "file"
        assert item.size == len(file_content)
        assert item.mime_type == "text/plain"
        assert item.created is not None
        assert item.modified is not None
        found_names.add(item.name)

    for file_name in file_names:
        assert file_name in found_names