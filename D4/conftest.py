import pytest
import sys
import os
from faker import Faker
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.api_client import YandexAPI

fake = Faker('ru_RU')
@pytest.fixture(scope="function")
def api() -> YandexAPI:
    return YandexAPI()
@pytest.fixture
def folder_factory(api):
    created_folders = []
    """Фабрика для создания папок"""
    def _create(name:str = None,prefix:str = 'test_folder'):
        if name is None:
            name = f"{prefix}_{fake.uuid4()[:8]}"
        folder_path = f'/{name}'

        response = api.post_folder(folder_path)
        assert response.status_code == 201
        created_folders.append(folder_path)
        return folder_path

    yield _create

    for folder_path in created_folders:
        response = api.delete_folder(folder_path, permanently=True)
