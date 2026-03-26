import os
import sys
from requests import Response

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import Y_FULL_URL, Y_PASSWORD
from core.request_wrapper import RequestWrapper

class YandexAPI():
    """Клиент для работы с API Яндекс.Диска"""

    def __init__(self) -> None:
        """Инициализация клиента"""
        self.url = Y_FULL_URL
        self.auth = Y_PASSWORD
        self.client = RequestWrapper(self.url, self.auth)

    def get_folder(self, folder_id)-> Response:
        """Получение папки"""
        response = self.client.get(f"{self.url}/resources/?path={folder_id}")
        return response

    def post_folder(self,path) -> Response:
        """Создание папки"""
        response = self.client.put(f"{self.url}/resources/?path={path}")
        return response

    def delete_folder(self, folder_path: str, permanently: bool = True) -> Response:
        """Удаление папки"""
        url = f"{self.url}/resources/?path={folder_path}"
        if not permanently:
            url += "&permanently=false"
        response = self.client.delete(url)
        return response

    def restore_folder(self, folder_path: str) -> Response:
        """Восстановление папки из корзины по исходному пути"""

        clean_path = folder_path.replace("disk:", "")
        url = f"{self.url}/trash/resources/restore/?path={clean_path}"
        response = self.client.put(url)
        return response


    def get_trash(self) -> Response:
        """Информация в корзине"""
        response = self.client.get(f"{self.url}/trash/resources")
        return response

    def get_upload_url(self, path: str, overwrite: bool = True) -> Response:
        params = {"path": path, "overwrite": str(overwrite).lower()}
        return self.client.get(f"{self.url}/resources/upload", params=params)



    def upload_file(self, upload_url: str, file_content: str, content_type: str = "text/plain") -> Response:
        headers = {"Content-Type": content_type}
        return self.client.put(upload_url, data=file_content, headers=headers)

    def copy_resource(self, from_path: str, to_path: str) -> Response:
        """Скопировать файл/папку"""
        params = {"from": from_path, "path": to_path}
        response = self.client.post(f"{self.url}/resources/copy", params=params)
        return response

    def get_download_url(self, path: str) -> Response:
        params = {"path": path}
        return self.client.get(f"{self.url}/resources/download", params=params)

    def download_file(self, download_url: str) -> Response:
        return self.client.get(download_url)

    def get_resource_info(self, path: str) -> Response:
        """Получить информацию о ресурсе (файл или папка)"""
        params = {"path": path}
        response = self.client.get(f"{self.url}/resources", params=params)
        return response
















