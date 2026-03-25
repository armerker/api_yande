import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.api_client import YandexAPI


@pytest.fixture(scope="function")
def api() -> YandexAPI:
    return YandexAPI()