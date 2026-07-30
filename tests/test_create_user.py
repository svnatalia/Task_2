import pytest
import requests
import allure
from data import Urls, ResponseMessages
from helpers import generate_user_data


class TestCreateUser:

    @allure.title("Успешное создание уникального пользователя")
    def test_create_unique_user_success(self, cleanup_user):
        #response = requests.post(Urls.CREATE_USER, json=user_data)
        user_data = generate_user_data()

        response = requests.post(Urls.CREATE_USER, json=user_data)
        
        token = response.json().get("accessToken")
        cleanup_user.append(token)

        assert response.status_code == 200
        assert response.json().get("success") is True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

        # Удаляем созданного юзера
       # token = response.json().get("accessToken")
      #  requests.delete(Urls.USER_DATA, headers={"Authorization": token})

    @allure.title("Ошибка при создании пользователя, который уже зарегистрирован")
    def test_create_existing_user_error(self, create_user_and_delete):
        _, existing_user_data, _ = create_user_and_delete
        
        # Пробуем зарегистрировать юзера с теми же данными
        response = requests.post(Urls.CREATE_USER, json=existing_user_data)
        
        # По документации ожидаем 403 Forbidden[cite: 1]
        assert response.status_code == 403
        assert response.json().get("success") is False
        assert response.json().get("message") == ResponseMessages.USER_ALREADY_EXISTS

    @allure.title("Ошибка при создании пользователя без одного из обязательных полей")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_required_field_error(self, missing_field):
        user_data = generate_user_data()
        del user_data[missing_field]  
        
        response = requests.post(Urls.CREATE_USER, json=user_data)
        
        # По документации ожидаем 403 Forbidden[cite: 1]
        assert response.status_code == 403
        assert response.json().get("success") is False
        assert response.json().get("message") == ResponseMessages.REQUIRED_FIELDS_MISSING