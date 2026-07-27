import requests
import allure
from data import Urls, ResponseMessages


class TestGetUserOrders:

    @allure.title("Успешное получение заказов авторизованного пользователя")
    def test_get_user_orders_with_auth_success(self, create_user_and_delete):
        _, _, token = create_user_and_delete
        headers = {"Authorization": token}

        # Создаем заказ для этого юзера, чтобы список не был пустым
        ingredients_res = requests.get(Urls.INGREDIENTS)
        ing_id = ingredients_res.json()["data"][0]["_id"]
        requests.post(Urls.ORDERS, headers=headers, json={"ingredients": [ing_id]})

        # Запрашиваем заказы
        response = requests.get(Urls.ORDERS, headers=headers)

        assert response.status_code == 200
        assert response.json().get("success") is True
        assert "orders" in response.json()
        assert isinstance(response.json().get("orders"), list)

    @allure.title("Ошибка при получении заказов неавторизованного пользователя")
    def test_get_user_orders_without_auth_error(self):
        response = requests.get(Urls.ORDERS)

        # Ожидаем 401 Unauthorized по документации[cite: 1]
        assert response.status_code == 401
        assert response.json().get("success") is False
        assert response.json().get("message") == ResponseMessages.UNAUTHORIZED