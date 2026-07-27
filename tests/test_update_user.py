import pytest
import requests
import allure
from data import Urls, ResponseMessages
from generate_data import generate_user_data


class TestUpdateUser:

    @allure.title("Успешное изменение данных пользователя с авторизацией")
    @pytest.mark.parametrize("field_to_update", ["email", "name"])
    def test_update_user_data_with_auth_success(self, create_user_and_delete, field_to_update):
        _, user_data, token = create_user_and_delete
        new_data = generate_user_data()

        payload = {field_to_update: new_data[field_to_update]}
        headers = {"Authorization": token}

        response = requests.patch(Urls.USER_DATA, headers=headers, json=payload)

        assert response.status_code == 200
        assert response.json().get("success") is True
        assert response.json().get("user").get(field_to_update) == new_data[field_to_update]

    @allure.title("Ошибка при изменении данных пользователя без авторизации")
    def test_update_user_data_without_auth_error(self, create_user_and_delete):
        _, _, _ = create_user_and_delete
        payload = {"name": "NewNameWithoutAuth"}

        response = requests.patch(Urls.USER_DATA, json=payload)

        # По документации ожидаем 401 Unauthorized[cite: 1]
        assert response.status_code == 401
        assert response.json().get("success") is False
        assert response.json().get("message") == ResponseMessages.UNAUTHORIZED