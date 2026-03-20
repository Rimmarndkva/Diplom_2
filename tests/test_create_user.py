import pytest
import requests
import allure
from urls import BASE_URL
from helpers import generate_random_string

class TestCreateUser:

    @allure.title('Успешное создание уникального пользователя')
    def test_create_unique_user(self):
        payload = {
            "email": f"test_qa_{generate_random_string()}@yandex.ru",
            "password": "Password123",
            "name": "TestQA"
        }
        with allure.step('Отправка запроса на создание пользователя'):
            response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
        
        assert response.status_code == 200
        assert "accessToken" in response.json()

    @allure.title('Ошибка при создании пользователя, который уже зарегистрирован')
    def test_create_duplicate_user(self, generate_user):
        with allure.step('Отправка повторного запроса с теми же данными'):
            response = requests.post(f"{BASE_URL}/api/auth/register", json=generate_user)
        
        assert response.status_code == 403
        assert response.json()["message"] == "User already exists"

    @allure.title('Ошибка при создании пользователя без обязательного поля')
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field(self, missing_field):
       
        payload = {
            "email": f"test_qa_{generate_random_string()}@yandex.ru",
            "password": "Password123",
            "name": "TestQA"
        }
        
        del payload[missing_field]

        with allure.step(f'Отправка запроса без обязательного поля: {missing_field}'):
            response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
        
        assert response.status_code == 403
        assert response.json()["message"] == "Email, password and name are required fields"