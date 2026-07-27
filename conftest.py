import pytest
import requests
from data import Urls
from generate_data import generate_user_data


@pytest.fixture
def user_data():
    #Возвращает сгенерированные данные нового пользователя
    return generate_user_data()


@pytest.fixture
def create_user_and_delete(user_data):
    #Создает пользователя перед тестом и удаляет его после выполнения теста 

    response = requests.post(Urls.CREATE_USER, json=user_data)
    token = response.json().get("accessToken")
    
    yield response, user_data, token
    
    # Удаляем юзера по токену
    if token:
        requests.delete(Urls.USER_DATA, headers={"Authorization": token})