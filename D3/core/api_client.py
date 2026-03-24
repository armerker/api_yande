import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import Y_FULL_URL, Y_PASSWORD
from core.request_wrapper import RequestWrapper


class YandexAPI:
    def __init__(self):
        self.url = Y_FULL_URL
        self.auth = Y_PASSWORD
        self.client = RequestWrapper(self.url, self.auth)

    def get_disk_info(self):
        """Получить информацию о диске"""
        return self.client.get(self.url)

    def get_resource(self, path: str = "/"):
        """Получить информацию о ресурсе по пути"""
        params = {"path": path}
        return self.client.get(self.url + "/resources", params=params)