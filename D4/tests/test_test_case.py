import allure
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.api_client import YandexAPI
from core.models import (
    UploadUrlResponse,
    CopyResponse,
    CopyConflictError,
    FileInfoResponse,
    DownloadUrlResponse
)


@allure.title("TC-04: Копирование файла")
def test_tc04_copy_file(api, folder_factory):
    """Тест кейс на копирование файлов в папки"""

    input_folder = folder_factory("input_data")
    output_folder = folder_factory("output_data")

    file_name = "data.txt"
    file_path = f"{input_folder}/{file_name}"
    file_content = "username=SDET\npassword=secret_key"

    upload_response = api.get_upload_url(file_path, overwrite=True)
    assert upload_response.status_code == 200
    upload_data = UploadUrlResponse(**upload_response.json())

    upload_file_response = api.upload_file(upload_data.href, file_content)
    assert upload_file_response.status_code in [200, 201]

    info_response = api.get_resource_info(file_path)
    assert info_response.status_code == 200
    file_info = FileInfoResponse(**info_response.json())
    assert file_info.name == file_name
    assert file_info.type == "file"

    output_file = f"{output_folder}/{file_name}"
    copy_response = api.copy_resource(file_path, output_file)
    assert copy_response.status_code == 201

    copy_data = CopyResponse(**copy_response.json())
    assert copy_data.method == "GET"
    assert "resources" in copy_data.href

    copy_response2 = api.copy_resource(file_path, output_file)
    assert copy_response2.status_code == 409

    error = CopyConflictError(**copy_response2.json())
    assert error.error == "DiskResourceAlreadyExistsError"

    output_info = api.get_resource_info(output_file)
    assert output_info.status_code == 200
    output_file_info = FileInfoResponse(**output_info.json())
    assert output_file_info.name == file_name
    assert output_file_info.size == len(file_content)



@allure.title("TC-05: Скачивание файла")
def test_tc05_download_file(api, folder_factory):
    """Тест кейс на загрузку и скачивание файлов"""

    folder = folder_factory("sdet_data")

    file_name = "data.txt"
    file_path = f"{folder}/{file_name}"
    file_content = "username=SDET\npassword=secret_key"

    upload_response = api.get_upload_url(file_path, overwrite=True)
    assert upload_response.status_code == 200
    upload_data = UploadUrlResponse(**upload_response.json())

    upload_file_response = api.upload_file(upload_data.href, file_content)
    assert upload_file_response.status_code in [200, 201]

    info_response = api.get_resource_info(file_path)
    assert info_response.status_code == 200
    file_info = FileInfoResponse(**info_response.json())
    assert file_info.name == file_name
    assert file_info.type == "file"

    download_response = api.get_download_url(file_path)
    assert download_response.status_code == 200
    download_data = DownloadUrlResponse(**download_response.json())

    file_response = api.download_file(download_data.href)
    assert file_response.status_code == 200
    assert file_response.text == file_content