import pytest
import requests
import allure
from data import Urls, ResponseMessages


class TestCreateOrder:

    @pytest.fixture(autouse=True)
    def setup_ingredients(self):
        #Метод для получения реальных хешей ингредиентов
        response = requests.get(Urls.INGREDIENTS)
        ingredients_data = response.json().get("data", [])
        if ingredients_data:
            self.valid_ingredient_ids = [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]
        else:
            self.valid_ingredient_ids = ["60d3b41abdacab0026a733c6"]

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ingredients_success(self, create_user_and_delete):
        _, _, token = create_user_and_delete
        payload = {"ingredients": self.valid_ingredient_ids}
        headers = {"Authorization": token}

        response = requests.post(Urls.ORDERS, headers=headers, json=payload)

        assert response.status_code == 200
        assert response.json().get("success") is True
        assert "order" in response.json()

    @allure.title("Создание заказа без авторизации, но с ингредиентами")
    def test_create_order_without_auth_success(self):
        payload = {"ingredients": self.valid_ingredient_ids}

        response = requests.post(Urls.ORDERS, json=payload)

        assert response.status_code == 200
        assert response.json().get("success") is True

    @allure.title("Ошибка при создании заказа без ингредиентов")
    def test_create_order_without_ingredients_error(self, create_user_and_delete):
        _, _, token = create_user_and_delete
        payload = {"ingredients": []}
        headers = {"Authorization": token}

        response = requests.post(Urls.ORDERS, headers=headers, json=payload)

        # Ожидаем 400 Bad Request по документации
        assert response.status_code == 400
        assert response.json().get("success") is False
        assert response.json().get("message") == ResponseMessages.INGREDIENTS_REQUIRED

    @allure.title("Ошибка при создании заказа с неверным хешем ингредиента")
    def test_create_order_invalid_ingredient_hash_error(self, create_user_and_delete):
        _, _, token = create_user_and_delete
        payload = {"ingredients": ["invalid_hash_123456789012345678901234"]}
        headers = {"Authorization": token}

        response = requests.post(Urls.ORDERS, headers=headers, json=payload)

        # Ожидаем 500 Internal Server Error по документации
        assert response.status_code == 500