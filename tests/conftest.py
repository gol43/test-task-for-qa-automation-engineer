import pytest
import requests

@pytest.fixture(scope="class")
def session():
    """Создаём сессию для всех тестов"""
    with requests.Session() as s:
        yield s

@pytest.fixture(scope="class")
def base_url():
    """Фейковый REST API для CRUD-операций с постами, пользователями и т.д. """
    return "https://jsonplaceholder.typicode.com"
