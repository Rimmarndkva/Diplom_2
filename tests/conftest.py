import pytest
import requests
import allure
from urls import BASE_URL
from helpers import generate_random_string

@pytest.fixture
def generate_user():
  
    payload = {
        "email": f"test_qa_{generate_random_string()}@yandex.ru",
        "password": "Password123",
        "name": "TestQA"
    }
    
    with allure.step('Предусловие: Создание пользователя'):
        requests.post(f"{BASE_URL}/api/auth/register", json=payload)
    
    return payload