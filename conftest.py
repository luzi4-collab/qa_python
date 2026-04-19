# фикстура для создания экземпляра класса BooksCollector перед каждым тестом

import pytest

from main import BooksCollector

@pytest.fixture(scope='function')
def collector():
    collector = BooksCollector()
    return collector
