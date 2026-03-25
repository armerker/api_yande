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

