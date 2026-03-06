import requests
import allure
import random
import string

BASE_URL = "https://stellarburgers.education-services.ru"

def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

class TestCreateUser:
    @allure.title('Успешное создание уникального пользователя')
    def test_create_unique_user(self):
        payload = {
            "email": f"test_qa_{generate_random_string()}@yandex.ru",
            "password": "Password123",
            "name": "TestQA"
        }
        
        response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
        
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title('Ошибка при создании пользователя, который уже зарегистрирован')
    def test_create_existing_user(self):
        payload = {
            "email": f"test_qa_{generate_random_string()}@yandex.ru",
            "password": "Password123",
            "name": "TestQA"
        }
        
        requests.post(f"{BASE_URL}/api/auth/register", json=payload)
        
        response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
        
        assert response.status_code == 403
        assert response.json()["message"] == "User already exists"

    @allure.title('Ошибка при создании пользователя без обязательного поля')
    def test_create_user_missing_field(self):
        payload = {
            "email": f"test_qa_{generate_random_string()}@yandex.ru",
            "name": "TestQA"
        }
        
        response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
        
        assert response.status_code == 403
        assert response.json()["message"] == "Email, password and name are required fields"