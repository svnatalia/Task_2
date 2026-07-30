import pytest
import requests
from data import Urls
from helpers import generate_user_data


#@pytest.fixture
#def user_data():
    #Возвращает сгенерированные данные нового пользователя
#    return generate_user_data()


#@pytest.fixture
#def create_user_and_delete(user_data):
    #Создает пользователя перед тестом и удаляет его после выполнения теста 

#    response = requests.post(Urls.CREATE_USER, json=user_data)
#    token = response.json().get("accessToken")
    
#    yield response, user_data, token
    
    # Удаляем юзера по токену
#    if token:
#        requests.delete(Urls.USER_DATA, headers={"Authorization": token})
@pytest.fixture
def create_user_and_delete():
    #Создаёт пользователя перед тестом и удаляет его после через yield
    user_data = generate_user_data()
    response = requests.post(Urls.CREATE_USER, json=user_data)
    token = response.json().get("accessToken")
    
    yield response, user_data, token
    
    # Постусловие: удаляем юзера в любом случае 
    if token:
        requests.delete(Urls.USER_DATA, headers={"Authorization": token})


@pytest.fixture
def cleanup_user():
    #Фикстура для очистки пользователя
    user_tokens = []
    yield user_tokens
    for token in user_tokens:
        if token:
            requests.delete(Urls.USER_DATA, headers={"Authorization": token})


@pytest.fixture
def valid_ingredients():
    #Получение валидных id ингредиентов для заказов
    response = requests.get(Urls.INGREDIENTS)
    ingredients_data = response.json().get("data", [])
    if ingredients_data:
        return [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]
    return ["60d3b41abdacab0026a733c6"]