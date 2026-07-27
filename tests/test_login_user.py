import requests
import allure
from data import Urls, ResponseMessages
from generate_data import generate_user_data


class TestLoginUser:

    @allure.title("Успешный логин существующим пользователем")
    def test_login_existing_user_success(self, create_user_and_delete):
        _, user_data, _ = create_user_and_delete

        payload = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        response = requests.post(Urls.LOGIN_USER, json=payload)

        assert response.status_code == 200
        assert response.json().get("success") is True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title("Ошибка при логине с неверным логином или паролем")
    def test_login_wrong_credentials_error(self):
        fake_data = generate_user_data()
        payload = {
            "email": fake_data["email"],
            "password": fake_data["password"]
        }
        response = requests.post(Urls.LOGIN_USER, json=payload)

        # По документации ожидаем 401 Unauthorized
        assert response.status_code == 401
        assert response.json().get("success") is False
        assert response.json().get("message") == ResponseMessages.INVALID_CREDENTIALS