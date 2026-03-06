import requests
import allure
import random
import string

BASE_URL = "https://stellarburgers.education-services.ru"

def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

class TestCreateOrder:

    def get_access_token(self):
        payload = {
            "email": f"test_qa_{generate_random_string()}@yandex.ru",
            "password": "Password123",
            "name": "TestQA"
        }
        response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
        return response.json().get("accessToken")

    def get_valid_ingredient_id(self):
        response = requests.get(f"{BASE_URL}/api/ingredients")

        return response.json()["data"][0]["_id"]

    @allure.title('Создание заказа с авторизацией и правильными ингредиентами')
    def test_create_order_with_auth_and_ingredients(self):
        token = self.get_access_token()
        ingredient_id = self.get_valid_ingredient_id()
        

        headers = {"Authorization": token}
        payload = {"ingredients": [ingredient_id]}
        
        response = requests.post(f"{BASE_URL}/api/orders", headers=headers, json=payload)
        
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title('Создание заказа без авторизации')
    def test_create_order_without_auth(self):
        ingredient_id = self.get_valid_ingredient_id()
        payload = {"ingredients": [ingredient_id]}
        

        response = requests.post(f"{BASE_URL}/api/orders", json=payload)
 
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title('Ошибка при создании заказа без ингредиентов')
    def test_create_order_without_ingredients(self):
        token = self.get_access_token()
        headers = {"Authorization": token}
        
        payload = {"ingredients": []} 
        
        response = requests.post(f"{BASE_URL}/api/orders", headers=headers, json=payload)
        
        assert response.status_code == 400
        assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title('Ошибка при создании заказа с неверным хешем ингредиентов')
    def test_create_order_invalid_ingredient_hash(self):
        token = self.get_access_token()
        headers = {"Authorization": token}
        
        payload = {"ingredients": ["invalid_hash_1234567890"]}
        
        response = requests.post(f"{BASE_URL}/api/orders", headers=headers, json=payload)
        
        assert response.status_code == 500