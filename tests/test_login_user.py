import requests
import allure
import random
import string

BASE_URL = "https://stellarburgers.education-services.ru"

def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

class TestLoginUser:
    
    @allure.title('Вход под существующим пользователем')
    def test_login_user(self):
        email = f"test_qa_{generate_random_string()}@yandex.ru"
        password = "Password123"
        
        payload_register = {
            "email": email,
            "password": password,
            "name": "TestQA"
        }
 
        requests.post(f"{BASE_URL}/api/auth/register", json=payload_register)
        

        payload_login = {
            "email": email,
            "password": password
        }
        response = requests.post(f"{BASE_URL}/api/auth/login", json=payload_login)
        
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title('Вход с неверным логином и паролем')
    def test_user_login_wrong_credentials(self):
        payload_login = {
            "email": f"wrong_{generate_random_string()}@yandex.ru",
            "password": "WrongPassword123"
        }


        response = requests.post(f"{BASE_URL}/api/auth/login", json=payload_login)
        
        assert response.status_code == 401
        assert response.json()["message"] == "email or password are incorrect"